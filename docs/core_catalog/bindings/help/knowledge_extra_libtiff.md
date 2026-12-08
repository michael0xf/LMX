# knowledge_extra:libtiff — method reference

Pinned source version: `4.7.2`. License: TIFF permissive license and Berkeley permissive notices with acknowledgment requirement for LZW; port/getopt BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_eeec952f04222238"></a>
## `LogL10fromY`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `double` | Linear luminance value to encode in logarithmic form. † |
| `arg2` | `int` | SGILOG encoding method selecting dithering or nondithered quantization. † |

**LMX result type:** `int`.

```c
extern int LogL10fromY ( double , int )
```

**Native result:** `int`.

**Call shape [`LogL10fromY`](../image.lm2#L80873):**

```lm2
image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

Source: [tiffio.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L630) · [tif_luv.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L888)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a5bc24f63861b7ce"></a>
## `LogL10toY`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | 10-bit logarithmic luminance code to decode. † |

**LMX result type:** `double`.

```c
extern double LogL10toY ( int )
```

**Native result:** `double`.

**LMX example:**

```lm2
image\tiff\libtiff\LogL10toY(0)
```

Source-grounded example from the component help. Expected result: 0.0. Execution: NOT_RUN.

**Call shape [`LogL10toY`](../image.lm2#L80743):**

```lm2
image\tiff\libtiff\LogL10toY(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

Source: [tiffio.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L617) · [tif_luv.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L878)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6a8196a96eae671d"></a>
## `LogL16fromY`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `double` | Linear luminance value to encode in logarithmic form. † |
| `arg2` | `int` | SGILOG encoding method selecting dithering or nondithered quantization. † |

**LMX result type:** `int`.

```c
extern int LogL16fromY ( double , int )
```

**Native result:** `int`.

**Call shape [`LogL16fromY`](../image.lm2#L80879):**

```lm2
image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

Source: [tiffio.h:629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L629) · [tif_luv.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L810)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4fca2cdd7ed0edba"></a>
## `LogL16toY`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | 16-bit logarithmic luminance code to decode. † |

**LMX result type:** `double`.

```c
extern double LogL16toY ( int )
```

**Native result:** `double`.

**Call shape [`LogL16toY`](../image.lm2#L80748):**

```lm2
image\tiff\libtiff\LogL16toY(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

Source: [tiffio.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L616) · [tif_luv.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L796)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5db8d9a7cc3299ac"></a>
## `LogLuv24fromXYZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@float` | Input CIE XYZ tristimulus values to encode as LogLuv. † |
| `arg2` | `int` | SGILOG encoding method selecting dithering or nondithered quantization. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t LogLuv24fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Call shape [`LogLuv24fromXYZ`](../image.lm2#L81965):**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

Source: [tiffio.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L632) · [tif_luv.c:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1057)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_106d81dd4e0dadd6"></a>
## `LogLuv24toXYZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Packed LogLuv color value to decode. † |
| `arg2` | `@float` | Output array receiving the three CIE XYZ components. † |

```c
extern void LogLuv24toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Call shape [`LogLuv24toXYZ`](../image.lm2#L82072):**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

Source: [tiffio.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L620) · [tif_luv.c:1027](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1027)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f4445094569745d7"></a>
## `LogLuv32fromXYZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@float` | Input CIE XYZ tristimulus values to encode as LogLuv. † |
| `arg2` | `int` | SGILOG encoding method selecting dithering or nondithered quantization. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t LogLuv32fromXYZ ( float * , int )
```

**Native result:** `uint32_t`.

**Call shape [`LogLuv32fromXYZ`](../image.lm2#L81971):**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

Source: [tiffio.h:633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L633) · [tif_luv.c:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5694797d6f607801"></a>
## `LogLuv32toXYZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint32_t` | Packed LogLuv color value to decode. † |
| `arg2` | `@float` | Output array receiving the three CIE XYZ components. † |

```c
extern void LogLuv32toXYZ ( uint32_t , float * )
```

**Native result:** `void`.

**Call shape [`LogLuv32toXYZ`](../image.lm2#L82078):**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

Source: [tiffio.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L621) · [tif_luv.c:1173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L1173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `@TIFFTagMethods`.

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

* This provides read/write access to the TIFFTagMethods within the TIFF * structure to application code without giving access to the private * TIFF structure.

**Native result:** `TIFFTagMethods *`.

**Call shape [`TIFFAccessTagMethods`](../image.lm2#L82320):**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-58)

Source: [tif_extension.c:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L53) · [tiffio.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L380) · [tif_extension.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Conversion state to initialize for CIELab/XYZ-to-RGB conversion. † |
| `arg2` | `@const_TIFFDisplay` | Display colorimetry and gamma parameters copied into the conversion state. † |
| `arg3` | `@float` | Reference-white CIE XYZ tristimulus values. † |

**LMX result type:** `int`.

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

Allocate conversion state structures and make look_up tables for the Yr,Yb,Yg <=> r,g,b conversions.

**Native result:** `int`.

**Call shape [`TIFFCIELabToRGBInit`](../image.lm2#L80946):**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-135)

Source: [tif_color.c:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L131) · [tiffio.h:637](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L637) · [tif_color.c:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Initialized conversion state containing the reference white. † |
| `arg2` | `uint32_t` | Input encoded CIELab lightness component. † |
| `arg3` | `int32_t` | Input CIELab a chromaticity component. † |
| `arg4` | `int32_t` | Input CIELab b chromaticity component. † |
| `arg5` | `@float` | Output CIE X tristimulus component. † |
| `arg6` | `@float` | Output CIE Y tristimulus component. † |
| `arg7` | `@float` | Output CIE Z tristimulus component. † |

```c
extern void TIFFCIELabToXYZ ( TIFFCIELabToRGB * , uint32_t , int32_t , int32_t , float * , float * , float * )
```

Convert color value from the CIE L*a*b* 1976 space to CIE XYZ.

**Native result:** `void`.

**Call shape [`TIFFCIELabToXYZ`](../image.lm2#L80968):**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-43)

Source: [tif_color.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L40) · [tiffio.h:639](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L639) · [tif_color.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L43)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `x` | `uint32_t` | Horizontal pixel coordinate used to select the tile. † |
| `y` | `uint32_t` | Vertical pixel coordinate used to select the tile. † |
| `z` | `uint32_t` | Depth coordinate used to select the tile in a volumetric image. † |
| `s` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `int`.

```c
extern int TIFFCheckTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Check an (x,y,z,s) coordinate against the image bounds.

**Native result:** `int`.

**Call shape [`TIFFCheckTile`](../image.lm2#L81857):**

```lm2
image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-109)

Source: [tif_tile.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L105) · [tiffio.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L559)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

Similar to TIFFWriteDirectory(), writes the directory out but leaves all data structures in memory so that it can be written again. This will make a partially written TIFF file readable before it is successfully completed/closed.

**Native result:** `int`.

**Call shape [`TIFFCheckpointDirectory`](../image.lm2#L82195):**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-292)

Source: [tif_dirwrite.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L286) · [tiffio.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L458) · [tif_dirwrite.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L292)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | A TIFF pointer. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

Auxiliary function to free the TIFF structure. Given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling _TIFFCleanup(), if you will need these ones to close the file.

**Native result:** `void`.

**Call shape [`TIFFCleanup`](../image.lm2#L82509):**

```lm2
image\tiff\libtiff\TIFFCleanup(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_close.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-44)

Source: [tif_close.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L35) · [tiffio.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L384)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |
| `arg3` | `thandle_t` | Client I/O handle passed to the supplied stream callbacks. † |
| `arg4` | `TIFFReadWriteProc` | Callback that reads bytes from the client stream. † |
| `arg5` | `TIFFReadWriteProc` | Callback that writes bytes to the client stream. † |
| `arg6` | `TIFFSeekProc` | Callback that changes the position in the client stream. † |
| `arg7` | `TIFFCloseProc` | Callback that closes the client stream. † |
| `arg8` | `TIFFSizeProc` | Callback that reports the size of the client stream. † |
| `arg9` | `TIFFMapFileProc` | Callback that maps the client file into memory. † |
| `arg10` | `TIFFUnmapFileProc` | Callback that releases a client-file memory mapping. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFClientOpen ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFClientOpen`](../image.lm2#L80790):**

```lm2
image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

Source: [tiffio.h:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L547) · [tif_open.c:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |
| `arg3` | `thandle_t` | Client I/O handle passed to the supplied stream callbacks. † |
| `arg4` | `TIFFReadWriteProc` | Callback that reads bytes from the client stream. † |
| `arg5` | `TIFFReadWriteProc` | Callback that writes bytes to the client stream. † |
| `arg6` | `TIFFSeekProc` | Callback that changes the position in the client stream. † |
| `arg7` | `TIFFCloseProc` | Callback that closes the client stream. † |
| `arg8` | `TIFFSizeProc` | Callback that reports the size of the client stream. † |
| `arg9` | `TIFFMapFileProc` | Callback that maps the client file into memory. † |
| `arg10` | `TIFFUnmapFileProc` | Callback that releases a client-file memory mapping. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFClientOpenExt ( const char * , const char * , thandle_t , TIFFReadWriteProc , TIFFReadWriteProc , TIFFSeekProc , TIFFCloseProc , TIFFSizeProc , TIFFMapFileProc , TIFFUnmapFileProc , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFClientOpenExt`](../image.lm2#L80820):**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

Source: [tiffio.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L551) · [tif_open.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `thandle_t`.

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

Return open file's clientdata.

**Native result:** `thandle_t`.

**Call shape [`TIFFClientdata`](../image.lm2#L82346):**

```lm2
image\tiff\libtiff\TIFFClientdata(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-835)

Source: [tif_open.c:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L832) · [tiffio.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L417) · [tif_open.c:835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | A TIFF pointer. |

```c
extern void TIFFClose ( TIFF * tif )
```

Close a previously opened TIFF file.

TIFFClose closes a file that was previously opened with TIFFOpen().
Any buffered data are flushed to the file, including the contents of
the current directory (if modified); and all resources are reclaimed.

**Native result:** `void`.

**Call shape [`TIFFClose`](../image.lm2#L82515):**

```lm2
image\tiff\libtiff\TIFFClose(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_close.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-155)

Source: [tif_close.c:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_close.c#L145) · [tiffio.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L385)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `arg3` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFComputeStrip ( TIFF * , uint32_t , uint16_t )
```

Compute which strip a (row,sample) value is in.

**Native result:** `uint32_t`.

**Call shape [`TIFFComputeStrip`](../image.lm2#L81763):**

```lm2
image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-35)

Source: [tif_strip.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L32) · [tiffio.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L566) · [tif_strip.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L35)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `x` | `uint32_t` | Horizontal pixel coordinate used to select the tile. † |
| `y` | `uint32_t` | Vertical pixel coordinate used to select the tile. † |
| `z` | `uint32_t` | Depth coordinate used to select the tile in a volumetric image. † |
| `s` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFComputeTile ( TIFF * tif , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Compute which tile an (x,y,z,s) value is in.

**Native result:** `uint32_t`.

**Call shape [`TIFFComputeTile`](../image.lm2#L81875):**

```lm2
image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-35)

Source: [tif_tile.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L32) · [tiffio.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L557)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@const_TIFFFieldArray` | Field-definition array describing the custom TIFF directory. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Native result:** `int`.

**Call shape [`TIFFCreateCustomDirectory`](../image.lm2#L81328):**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

Source: [tiffio.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L446) · [tif_dir.c:1742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1742)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateDirectory ( TIFF * )
```

Setup for a new directory. Should we automatically call TIFFWriteDirectory() if the current one is dirty?

The newly created directory will not exist on the file till
TIFFWriteDirectory(), TIFFFlush() or TIFFClose() is called.

**Native result:** `int`.

**Call shape [`TIFFCreateDirectory`](../image.lm2#L82201):**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1730)

Source: [tif_dir.c:1723](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1723) · [tiffio.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L445) · [tif_dir.c:1730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1730)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5a11271476b2fbd4"></a>
## `TIFFCreateEXIFDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateEXIFDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFCreateEXIFDirectory`](../image.lm2#L82206):**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

Source: [tiffio.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L447) · [tif_dir.c:1767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

Creates the EXIF GPS custom directory

**Native result:** `int`.

**Call shape [`TIFFCreateGPSDirectory`](../image.lm2#L82212):**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1777)

Source: [tif_dir.c:1774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1774) · [tiffio.h:448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L448) · [tif_dir.c:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

Return file offset of the current directory.

**Native result:** `uint64_t`.

**Call shape [`TIFFCurrentDirOffset`](../image.lm2#L82384):**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2260)

Source: [tif_dir.c:2257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2257) · [tiffio.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L437) · [tif_dir.c:2260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tdir_t`.

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

Return index of the current directory.

**Native result:** `tdir_t`.

**Call shape [`TIFFCurrentDirectory`](../image.lm2#L82330):**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-876)

Source: [tif_open.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L873) · [tiffio.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L435) · [tif_open.c:876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L876)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

Return current row being read/written.

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentRow`](../image.lm2#L82356):**

```lm2
image\tiff\libtiff\TIFFCurrentRow(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-871)

Source: [tif_open.c:868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L868) · [tiffio.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L434) · [tif_open.c:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L871)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

Return current strip.

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentStrip`](../image.lm2#L82362):**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-881)

Source: [tif_open.c:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L878) · [tiffio.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L438) · [tif_open.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L881)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

Return current tile.

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentTile`](../image.lm2#L82455):**

```lm2
image\tiff\libtiff\TIFFCurrentTile(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-886)

Source: [tif_open.c:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L883) · [tiffio.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L439)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFDataType` | TIFF data type whose storage width is requested. † |

**LMX result type:** `int`.

```c
extern int TIFFDataWidth ( TIFFDataType )
```

table of tag datatype widths within TIFF file.

Return size of TIFFDataType within TIFF-file in bytes

**Native result:** `int`.

**Call shape [`TIFFDataWidth`](../image.lm2#L80481):**

```lm2
image\tiff\libtiff\TIFFDataWidth(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-695)

Source: [tif_dirinfo.c:692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L692) · [tiffio.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L588) · [tif_dirinfo.c:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L695)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `request` | `uint32_t` | Requested number of rows per strip; zero requests the library default. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

Compute a default strip size based on the image characteristics and a requested value. If the request is <1 then we choose a strip size according to certain heuristics.

**Native result:** `uint32_t`.

**Call shape [`TIFFDefaultStripSize`](../image.lm2#L81509):**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-252)

Source: [tif_strip.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L246) · [tiffio.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L413)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@uint32_t` | Input requested tile width and output adjusted/default tile width. † |
| `arg3` | `@uint32_t` | Input requested tile height and output adjusted/default tile height. † |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

Compute a default tile size based on the image characteristics and a requested value. If a request is <1 then we choose a size according to certain heuristics.

**Native result:** `void`.

**Call shape [`TIFFDefaultTileSize`](../image.lm2#L81343):**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-260)

Source: [tif_tile.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L254) · [tiffio.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L414) · [tif_tile.c:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

This is an advanced writing function that must be used in a particular sequence, and generally together with TIFFForceStrileArrayWriting(), to make its intended effect. Its aim is to modify the location where the [Strip/Tile][Offsets/ByteCounts] arrays are located in the file. More precisely, when TIFFWriteCheck() will be called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.

Its effect is only valid for the current directory, and before
TIFFWriteDirectory() is first called, and  will be reset when
changing directory.

The typical sequence of calls is:
TIFFOpen()
[ TIFFCreateDirectory(tif) ]
Set fields with calls to TIFFSetField(tif, ...)
TIFFDeferStrileArrayWriting(tif)
TIFFWriteCheck(tif, ...)
TIFFWriteDirectory(tif)
... potentially create other directories and come back to the above directory
TIFFForceStrileArrayWriting(tif): emit the arrays at the end of file

Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape [`TIFFDeferStrileArrayWriting`](../image.lm2#L82221):**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-268)

Source: [tif_dirwrite.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L243) · [tiffio.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L460) · [tif_dirwrite.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg2` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form `TIFFError`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-46)

Source: [tiffio.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L498) · [tif_error.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Client handle supplied to the extended diagnostic handler. † |
| `arg2` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg3` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFErrorExt`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

Source: [tiffio.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L500) · [tif_error.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg3` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFErrorExtR`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

Source: [tiffio.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L513) · [tif_error.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Already-open file descriptor used for TIFF input and output. † |
| `arg2` | `const_char_ptr` | File name retained for TIFF diagnostics. † |
| `arg3` | `const_char_ptr` | File access mode and TIFF-specific opening options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFFdOpen`](../image.lm2#L80893):**

```lm2
image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-210) · [tif_win32.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-209)

Source: [tiffio.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L544)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Already-open file descriptor used for TIFF input and output. † |
| `arg2` | `const_char_ptr` | File name retained for TIFF diagnostics. † |
| `arg3` | `const_char_ptr` | File access mode and TIFF-specific opening options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFFdOpenExt`](../image.lm2#L80909):**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-215) · [tif_win32.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-214)

Source: [tiffio.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L545)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `TIFFDataType`.

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Native result:** `TIFFDataType`.

**Call shape [`TIFFFieldDataType`](../image.lm2#L82552):**

```lm2
image\tiff\libtiff\TIFFFieldDataType(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

Source: [tiffio.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L357) · [tif_dirinfo.c:959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldIsAnonymous`](../image.lm2#L82570):**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

Source: [tiffio.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L367) · [tif_dirinfo.c:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L967)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Native result:** `const char *`.

**Call shape [`TIFFFieldName`](../image.lm2#L82561):**

```lm2
image\tiff\libtiff\TIFFFieldName(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

Source: [tiffio.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L356) · [tif_dirinfo.c:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L957)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldPassCount`](../image.lm2#L82575):**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

Source: [tiffio.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L358) · [tif_dirinfo.c:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldReadCount`](../image.lm2#L82580):**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

Source: [tiffio.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L359) · [tif_dirinfo.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L963)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

Return size of count parameter of TIFFSetField() and TIFFGetField() and also if it is required: 0=none, 2=uint16_t, 4=uint32_t

**Native result:** `int`.

**Call shape [`TIFFFieldSetGetCountSize`](../image.lm2#L82587):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-815)

Source: [tif_dirinfo.c:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L811) · [tiffio.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L364) · [tif_dirinfo.c:815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L815)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

Return internal storage size of TIFFSetGetFieldType in bytes. TIFFSetField() and TIFFGetField() have to provide the parameter accordingly. Replaces internal functions _TIFFDataSize() and _TIFFSetGetFieldSize() with now extern available function TIFFFieldSetGetSize().

**Native result:** `int`.

**Call shape [`TIFFFieldSetGetSize`](../image.lm2#L82595):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-731)

Source: [tif_dirinfo.c:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L725) · [tiffio.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L362) · [tif_dirinfo.c:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L731)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFFieldTag`](../image.lm2#L82609):**

```lm2
image\tiff\libtiff\TIFFFieldTag(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

Source: [tiffio.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L355) · [tif_dirinfo.c:955](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L955)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_char_ptr` | Registered TIFF field name to look up. † |

**LMX result type:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFieldWithName`](../image.lm2#L81161):**

```lm2
image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

Source: [tiffio.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L353) · [tif_dirinfo.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |

**LMX result type:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFieldWithTag`](../image.lm2#L81460):**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

Source: [tiffio.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L352) · [tif_dirinfo.c:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L933)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@const_TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldWriteCount`](../image.lm2#L82600):**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

Source: [tiffio.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L360) · [tif_dirinfo.c:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * TIFFFileName ( TIFF * )
```

Return open file's name.

**Native result:** `const char *`.

**Call shape [`TIFFFileName`](../image.lm2#L82183):**

```lm2
image\tiff\libtiff\TIFFFileName(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-805)

Source: [tif_open.c:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L802) · [tiffio.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L496) · [tif_open.c:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L805)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFileno ( TIFF * )
```

Return open file's I/O descriptor.

**Native result:** `int`.

**Call shape [`TIFFFileno`](../image.lm2#L82227):**

```lm2
image\tiff\libtiff\TIFFFileno(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-820)

Source: [tif_open.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L817) · [tiffio.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L415) · [tif_open.c:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L820)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |

**LMX result type:** `@const_TIFFCodec`.

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Native result:** `const TIFFCodec *`.

**Call shape [`TIFFFindCODEC`](../image.lm2#L82716):**

```lm2
image\tiff\libtiff\TIFFFindCODEC(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

Source: [tiffio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L316) · [tif_compress.c:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `arg3` | `TIFFDataType` | Required TIFF field data type, or TIFF_ANY for any type. † |

**LMX result type:** `@const_TIFFField`.

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFindField`](../image.lm2#L81565):**

```lm2
image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

Source: [tiffio.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L351) · [tif_dirinfo.c:881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L881)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFlush ( TIFF * tif )
```

TIFF Library.

**Native result:** `int`.

**Call shape [`TIFFFlush`](../image.lm2#L82403):**

```lm2
image\tiff\libtiff\TIFFFlush(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_flush.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-30)

Source: [tif_flush.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L25) · [tiffio.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L386)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFlushData ( TIFF * tif )
```

Flush buffered data to the file.

Frank Warmerdam'2000: I modified this to return 1 if TIFF_BEENWRITING
is not set, so that TIFFFlush() will proceed to write out the directory.
The documentation says returning 1 is an error indicator, but not having
been writing isn't exactly a an error.  Hopefully this doesn't cause
problems for other people.

**Native result:** `int`.

**Call shape [`TIFFFlushData`](../image.lm2#L82409):**

```lm2
image\tiff\libtiff\TIFFFlushData(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_flush.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-146)

Source: [tif_flush.c:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L137) · [tiffio.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L387)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

This is an advanced writing function that must be used in a particular sequence, and together with TIFFDeferStrileArrayWriting(), to make its intended effect. Its aim is to force the writing of the [Strip/Tile][Offsets/ByteCounts] arrays at the end of the file, when they have not yet been rewritten.

The typical sequence of calls is:
TIFFOpen()
[ TIFFCreateDirectory(tif) ]
Set fields with calls to TIFFSetField(tif, ...)
TIFFDeferStrileArrayWriting(tif)
TIFFWriteCheck(tif, ...)
TIFFWriteDirectory(tif)
... potentially create other directories and come back to the above directory
TIFFForceStrileArrayWriting(tif)

Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape [`TIFFForceStrileArrayWriting`](../image.lm2#L82235):**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-76)

Source: [tif_flush.c:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L57) · [tiffio.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L461) · [tif_flush.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_flush.c#L76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

Release storage associated with a directory.

**Native result:** `void`.

**Call shape [`TIFFFreeDirectory`](../image.lm2#L82393):**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1659)

Source: [tif_dir.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1656) · [tiffio.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L444) · [tif_dir.c:1659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Nonzero selects the bit-reversal lookup table; zero selects the identity table. † |

**LMX result type:** `const_uchar_ptr`.

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Native result:** `const unsigned char *`.

**Call shape [`TIFFGetBitRevTable`](../image.lm2#L80734):**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

Source: [tiffio.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L603) · [tif_swab.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_char_ptr` | Name identifying a client-information entry on this TIFF handle. † |

**LMX result type:** `@`.

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Native result:** `void *`.

**Call shape [`TIFFGetClientInfo`](../image.lm2#L81150):**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

Source: [tiffio.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L381) · [tif_extension.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFCloseProc`.

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

Return pointer to file close method.

**Native result:** `TIFFCloseProc`.

**Call shape [`TIFFGetCloseProc`](../image.lm2#L82117):**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-934)

Source: [tif_open.c:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L931) · [tiffio.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L430) · [tif_open.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L934)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

### Arguments

No arguments.

**LMX result type:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

Get list of configured codecs, both built-in and registered by user. Caller is responsible to free this structure.

**Result:** returns array of TIFFCodec records (the last record should be NULL)
or NULL if function failed.

**Call shape [`TIFFGetConfiguredCODECs`](../image.lm2#L82098):**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tif_compress.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-285)

Source: [tif_compress.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L277) · [tiffio.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L320)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2b008a5394fb44b1"></a>
## `TIFFGetField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tag` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
extern int TIFFGetField ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Call form `TIFFGetField`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_dir.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1607)

Source: [tiffio.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L388)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4fcd502ccb905ce"></a>
## `TIFFGetFieldDefaulted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tag` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
extern int TIFFGetFieldDefaulted ( TIFF * tif , uint32_t tag , ... )
```

**Native result:** `int`.

**Call form `TIFFGetFieldDefaulted`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_aux.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-477)

Source: [tiffio.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFMapFileProc`.

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

Return pointer to memory mapping method.

**Native result:** `TIFFMapFileProc`.

**Call shape [`TIFFGetMapFileProc`](../image.lm2#L82127):**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-944)

Source: [tif_open.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L941) · [tiffio.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L432) · [tif_open.c:944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L944)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d3fb917aa6d28da6"></a>
## `TIFFGetMaxCompressionRatio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetMaxCompressionRatio ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFGetMaxCompressionRatio`](../image.lm2#L82464):**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_compress.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-195)

Source: [tiffio.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFGetMode ( TIFF * )
```

Return read/write mode.

**Native result:** `int`.

**Call shape [`TIFFGetMode`](../image.lm2#L82241):**

```lm2
image\tiff\libtiff\TIFFGetMode(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-850)

Source: [tif_open.c:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L847) · [tiffio.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L419) · [tif_open.c:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L850)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

Return pointer to file read method.

**Native result:** `TIFFReadWriteProc`.

**Call shape [`TIFFGetReadProc`](../image.lm2#L82137):**

```lm2
image\tiff\libtiff\TIFFGetReadProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-919)

Source: [tif_open.c:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L916) · [tiffio.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L427) · [tif_open.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L919)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFSeekProc`.

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

Return pointer to file seek method.

**Native result:** `TIFFSeekProc`.

**Call shape [`TIFFGetSeekProc`](../image.lm2#L82153):**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-929)

Source: [tif_open.c:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L926) · [tiffio.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L429) · [tif_open.c:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L929)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFSizeProc`.

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

Return pointer to file size requesting method.

**Native result:** `TIFFSizeProc`.

**Call shape [`TIFFGetSizeProc`](../image.lm2#L82163):**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-939)

Source: [tif_open.c:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L936) · [tiffio.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L431) · [tif_open.c:939](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileByteCount`](../image.lm2#L81521):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:8524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8524)

Source: [tif_dirread.c:8522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8522) · [tiffio.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L606)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |
| `pbErr` | `@int` | Output error flag set when the strile metadata cannot be read. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCountWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileByteCountWithErr`](../image.lm2#L81707):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:8531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8531)

Source: [tif_dirread.c:8529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8529) · [tiffio.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileOffset`](../image.lm2#L81528):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:8507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8507)

Source: [tif_dirread.c:8505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8505) · [tiffio.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L605)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |
| `pbErr` | `@int` | Output error flag set when the strile metadata cannot be read. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffsetWithErr ( TIFF * tif , uint32_t strile , int * pbErr )
```

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileOffsetWithErr`](../image.lm2#L81715):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:8514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8514)

Source: [tif_dirread.c:8512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L8512) · [tiffio.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L607)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFGetTagListCount ( TIFF * )
```

* Stuff, related to tag handling and creating custom tags.

TIFF Library.

Various routines support external extension of the tag set, and other
application extension capabilities.

**Native result:** `int`.

**Call shape [`TIFFGetTagListCount`](../image.lm2#L82247):**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-34)

Source: [tif_extension.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L25) · [tiffio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L335) · [tiffio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L338) · [tif_extension.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L34)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e8a6abc74f90ea2"></a>
## `TIFFGetTagListEntry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tag_index` | `int` | Index of the tag entry in the directory tag list. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFGetTagListEntry ( TIFF * , int tag_index )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFGetTagListEntry`](../image.lm2#L81192):**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

Source: [tiffio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L339) · [tif_extension.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFUnmapFileProc`.

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

Return pointer to memory unmapping method.

**Native result:** `TIFFUnmapFileProc`.

**Call shape [`TIFFGetUnmapFileProc`](../image.lm2#L82173):**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-949)

Source: [tif_open.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L946) · [tiffio.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L433) · [tif_open.c:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L949)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
extern const char * TIFFGetVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`TIFFGetVersion`](../image.lm2#L82087):**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tif_version.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=en#line-28)

Source: [tiffio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

Return pointer to file write method.

**Native result:** `TIFFReadWriteProc`.

**Call shape [`TIFFGetWriteProc`](../image.lm2#L82143):**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-924)

Source: [tif_open.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L921) · [tiffio.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L428) · [tif_open.c:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L924)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsBigEndian ( TIFF * )
```

Return nonzero if given file was written in big-endian order.

**Native result:** `int`.

**Call shape [`TIFFIsBigEndian`](../image.lm2#L82253):**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-906)

Source: [tif_open.c:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L903) · [tiffio.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L425) · [tif_open.c:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L906)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

Return nonzero if given file is BigTIFF style.

**Native result:** `int`.

**Call shape [`TIFFIsBigTIFF`](../image.lm2#L82259):**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-914)

Source: [tif_open.c:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L911) · [tiffio.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L426) · [tif_open.c:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

Return nonzero if the file has byte-swapped data.

**Native result:** `int`.

**Call shape [`TIFFIsByteSwapped`](../image.lm2#L82265):**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-891)

Source: [tif_open.c:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L888) · [tiffio.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L422) · [tif_open.c:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |

**LMX result type:** `int`.

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

Check whether we have working codec for the specific coding scheme.

**Result:** returns 1 if the codec is configured and working. Otherwise
0 will be returned.

**Call shape [`TIFFIsCODECConfigured`](../image.lm2#L82707):**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-146)

Source: [tif_codec.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L139) · [tiffio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L319) · [tif_codec.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_codec.c#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

Return nonzero if the data is returned in MSB-to-LSB bit order.

**Native result:** `int`.

**Call shape [`TIFFIsMSB2LSB`](../image.lm2#L82271):**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-901)

Source: [tif_open.c:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L898) · [tiffio.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L424) · [tif_open.c:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsTiled ( TIFF * )
```

Return nonzero if file is organized in tiles; zero if organized as strips.

**Native result:** `int`.

**Call shape [`TIFFIsTiled`](../image.lm2#L82277):**

```lm2
image\tiff\libtiff\TIFFIsTiled(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-866)

Source: [tif_open.c:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L862) · [tiffio.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L421) · [tif_open.c:866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsUpSampled ( TIFF * )
```

Return nonzero if the data is returned up-sampled.

**Native result:** `int`.

**Call shape [`TIFFIsUpSampled`](../image.lm2#L82283):**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-896)

Source: [tif_open.c:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L893) · [tiffio.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L423) · [tif_open.c:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L896)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFLastDirectory ( TIFF * )
```

Return an indication of whether or not we are at the last directory in the file.

**Native result:** `int`.

**Call shape [`TIFFLastDirectory`](../image.lm2#L82289):**

```lm2
image\tiff\libtiff\TIFFLastDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2266)

Source: [tif_dir.c:2262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2262) · [tiffio.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L449) · [tif_dir.c:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2266)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_TIFFFieldInfo_array` | Array of additional TIFF field definitions to register. † |
| `arg3` | `uint32_t` | Number of field definitions in info. † |

**LMX result type:** `int`.

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Native result:** `int`.

**Call shape [`TIFFMergeFieldInfo`](../image.lm2#L81126):**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

Source: [tiffio.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L666) · [tif_dirinfo.c:1244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirinfo.c#L1244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tdir_t`.

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

Count the number of directories in a file.

**Native result:** `tdir_t`.

**Call shape [`TIFFNumberOfDirectories`](../image.lm2#L82336):**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2069)

Source: [tif_dir.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2066) · [tiffio.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L436) · [tif_dir.c:2069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2069)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

Compute how many strips are in an image.

**Native result:** `uint32_t`.

**Call shape [`TIFFNumberOfStrips`](../image.lm2#L82368):**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-76)

Source: [tif_strip.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L73) · [tiffio.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L567) · [tif_strip.c:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

Compute how many tiles are in an image.

**Native result:** `uint32_t`.

**Call shape [`TIFFNumberOfTiles`](../image.lm2#L82374):**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-146)

Source: [tif_tile.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L143) · [tiffio.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L561) · [tif_tile.c:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

Open a TIFF file for read/writing.

**Native result:** `TIFF *`.

**Call shape [`TIFFOpen`](../image.lm2#L80724):**

```lm2
image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-233) · [tif_win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-246)

Source: [tif_unix.c:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L230) · [tiffio.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L537) · [tif_unix.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenExt`](../image.lm2#L80762):**

```lm2
image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238) · [tif_win32.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-251)

Source: [tiffio.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L538) · [tif_unix.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L238)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cc2c2737f00f8acd"></a>
## `TIFFOpenOptionsAlloc`

### Arguments

No arguments.

**LMX result type:** `@TIFFOpenOptions`.

```c
extern TIFFOpenOptions * TIFFOpenOptionsAlloc ( void )
```

**Native result:** `TIFFOpenOptions *`.

**Call shape [`TIFFOpenOptionsAlloc`](../image.lm2#L82106):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tif_open.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-80)

Source: [tiffio.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0d93ccd814d07697"></a>
## `TIFFOpenOptionsFree`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

```c
extern void TIFFOpenOptionsFree ( TIFFOpenOptions * )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsFree`](../image.lm2#L82533):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

Source: [tiffio.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L518) · [tif_open.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L87)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b6ed0ba09abd0ae8"></a>
## `TIFFOpenOptionsSetErrorHandlerExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `handler` | `TIFFErrorHandlerExtR` | Per-handle error or warning callback installed in the open options. † |
| `errorhandler_user_data` | `@` | User context passed to the configured error handler. † |

```c
extern void TIFFOpenOptionsSetErrorHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * errorhandler_user_data )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetErrorHandlerExtR`](../image.lm2#L80981):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-121)

Source: [tiffio.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L529)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `max_cumulated_mem_alloc` | `tmsize_t` | Maximum cumulative allocation size in bytes allowed for the TIFF handle. † |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

Define a limit in bytes for the cumulated memory allocations done by libtiff on a given TIFF handle. If max_cumulated_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxSingleMemAlloc() will be applied.

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../image.lm2#L81019):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-106)

Source: [tif_open.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L100) · [tiffio.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L523)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `max_single_mem_alloc` | `tmsize_t` | Maximum permitted size in bytes of one allocation made through the TIFF handle. † |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

Define a limit in bytes for a single memory allocation done by libtiff. If max_single_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxCumulatedMemAlloc() will be applied.

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../image.lm2#L81032):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-94)

Source: [tif_open.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L89) · [tiffio.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L520)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `warn_about_unknown_tags` | `int` | Whether unknown TIFF tags produce warnings. † |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

Whether a warning should be emitted when encountering a unknown tag. Default is FALSE since libtiff 4.7.1

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../image.lm2#L81005):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-115)

Source: [tif_open.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L112) · [tiffio.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_df072e46746d1476"></a>
## `TIFFOpenOptionsSetWarningHandlerExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `handler` | `TIFFErrorHandlerExtR` | Per-handle error or warning callback installed in the open options. † |
| `warnhandler_user_data` | `@` | User context passed to the configured warning handler. † |

```c
extern void TIFFOpenOptionsSetWarningHandlerExtR ( TIFFOpenOptions * opts , TIFFErrorHandlerExtR handler , void * warnhandler_user_data )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetWarningHandlerExtR`](../image.lm2#L80993):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-129)

Source: [tiffio.h:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L533)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_wchar_t_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

Open a TIFF file with a Unicode filename, for read/writing.

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenW`](../image.lm2#L80833):**

```lm2
image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-279) · [tif_win32.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-302)

Source: [tif_unix.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L276) · [tiffio.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L540) · [tif_unix.c:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_wchar_t_ptr` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const_char_ptr` | File opening mode and TIFF-specific mode options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenWExt`](../image.lm2#L80847):**

```lm2
image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283) · [tif_win32.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-307)

Source: [tiffio.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L541) · [tif_unix.c:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_unix.c#L283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@FILE` | C file stream used by the operation. † |
| `arg3` | `long` | Flags selecting extra directory details to print. † |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

Print the contents of the current directory to the specified stdio file stream.

**Native result:** `void`.

**Call shape [`TIFFPrintDirectory`](../image.lm2#L81222):**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-248)

Source: [tif_print.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L244) · [tiffio.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L474) · [tif_print.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_print.c#L248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | RGBA conversion state initialized from the TIFF image. † |
| `arg2` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg3` | `int` | Whether decoding stops when an error is encountered. † |
| `arg4` | `char_array_1024_parameter` | Caller-supplied 1024-character buffer receiving a diagnostic on failure. † |

**LMX result type:** `int`.

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape [`TIFFRGBAImageBegin`](../image.lm2#L81048):**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

Source: [tiffio.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L491) · [tif_getimage.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L311)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2372a73a4af01b09"></a>
## `TIFFRGBAImageEnd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | RGBA conversion state initialized from the TIFF image. † |

```c
extern void TIFFRGBAImageEnd ( TIFFRGBAImage * )
```

**Native result:** `void`.

**Call shape [`TIFFRGBAImageEnd`](../image.lm2#L82542):**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

Source: [tiffio.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L494) · [tif_getimage.c:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L254)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_327d51e00922fa33"></a>
## `TIFFRGBAImageGet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | RGBA conversion state initialized from the TIFF image. † |
| `arg2` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |
| `arg3` | `uint32_t` | Width in pixels of the requested RGBA raster. † |
| `arg4` | `uint32_t` | Height in pixels of the requested RGBA raster. † |

**LMX result type:** `int`.

```c
extern int TIFFRGBAImageGet ( TIFFRGBAImage * , uint32_t * , uint32_t , uint32_t )
```

**Native result:** `int`.

**Call shape [`TIFFRGBAImageGet`](../image.lm2#L81064):**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

Source: [tiffio.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L492) · [tif_getimage.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `char_array_1024_parameter` | Caller-supplied 1024-character buffer receiving a diagnostic on failure. † |

**LMX result type:** `int`.

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape [`TIFFRGBAImageOK`](../image.lm2#L81112):**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

Source: [tiffio.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L490) · [tif_getimage.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L84)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3d3392e9d73b2725"></a>
## `TIFFRasterScanlineSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFRasterScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFRasterScanlineSize`](../image.lm2#L82425):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-409)

Source: [tiffio.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

Return the number of bytes required to store a complete decoded and packed raster scanline (as opposed to the I/O size returned by TIFFScanlineSize which may be less if data is store as separate planes).

**Native result:** `uint64_t`.

**Call shape [`TIFFRasterScanlineSize64`](../image.lm2#L82471):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-391)

Source: [tif_strip.c:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L385) · [tiffio.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L399)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3eac30a68537a58c"></a>
## `TIFFRawStripSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFRawStripSize ( TIFF * tif , uint32_t strip )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFRawStripSize`](../image.lm2#L81539):**

```lm2
image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-202)

Source: [tiffio.h:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L404)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

Compute the # bytes in a raw strip.

**Native result:** `uint64_t`.

**Call shape [`TIFFRawStripSize64`](../image.lm2#L81551):**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-187)

Source: [tif_strip.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L184) · [tiffio.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `bp` | `@` | Caller-provided raw-data buffer, or null to allocate a buffer in the library. † |
| `size` | `tmsize_t` | Size in bytes of the raw-data buffer. † |

**LMX result type:** `int`.

```c
extern int TIFFReadBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Setup the raw data buffer in preparation for reading a strip of raw data. If the buffer is specified as zero, then a buffer of appropriate size is allocated by the library. Otherwise, the client must guarantee that the buffer is large enough to hold any individual strip of raw data.

**Native result:** `int`.

**Call shape [`TIFFReadBufferSetup`](../image.lm2#L81252):**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1486)

Source: [tif_read.c:1477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1477) · [tiffio.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L440)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |
| `infoarray` | `@const_TIFFFieldArray` | Field-definition array describing the custom TIFF directory. † |

**LMX result type:** `int`.

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

Read custom directory from the arbitrary offset. The code is very similar to TIFFReadDirectory().

**Native result:** `int`.

**Call shape [`TIFFReadCustomDirectory`](../image.lm2#L81436):**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:5374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5374)

Source: [tif_dirread.c:5370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5370) · [tiffio.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L393)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

Read the next TIFF directory from a file and convert it to the internal format. We read directories sequentially.

**Native result:** `int`.

**Call shape [`TIFFReadDirectory`](../image.lm2#L82416):**

```lm2
image\tiff\libtiff\TIFFReadDirectory(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4328)

Source: [tif_dirread.c:4324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L4324) · [tiffio.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L392)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

EXIF is important special case of custom IFD, so we have a special function to read it.

**Native result:** `int`.

**Call shape [`TIFFReadEXIFDirectory`](../image.lm2#L81402):**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5560)

Source: [tif_dirread.c:5556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5556) · [tiffio.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L395)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |
| `buf` | `@` | Destination buffer receiving the requested strip or tile data. † |
| `size` | `tmsize_t` | Maximum number of bytes to read or decode; -1 requests the full strip or tile. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFReadEncodedStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Read a strip of data and decompress the specified amount into the user-supplied buffer.

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadEncodedStrip`](../image.lm2#L81582):**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-570)

Source: [tif_read.c:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L566) · [tiffio.h:568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L568)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tile` | `uint32_t` | Tile index identifying the tile to access. † |
| `buf` | `@` | Destination buffer receiving the requested strip or tile data. † |
| `size` | `tmsize_t` | Maximum number of bytes to read or decode; -1 requests the full strip or tile. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFReadEncodedTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Read a tile of data and decompress the specified amount into the user-supplied buffer.

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadEncodedTile`](../image.lm2#L81632):**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1039)

Source: [tif_read.c:1035](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1035) · [tiffio.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L572)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose decoder state is used. † |
| `inbuf` | `@` | Encoded input buffer; its bytes must be writable because bit reversal may be needed. † |
| `insize` | `tmsize_t` | Size in bytes of the encoded input buffer. † |
| `outbuf` | `@` | Destination buffer for the decompressed strip or tile. † |
| `outsize` | `tmsize_t` | Requested size in bytes of decompressed output. † |

**LMX result type:** `int`.

```c
extern int TIFFReadFromUserBuffer ( TIFF * tif , uint32_t strile , void * inbuf , tmsize_t insize , void * outbuf , tmsize_t outsize )
```

Use the provided input buffer (inbuf, insize) and decompress it into (outbuf, outsize). This function replaces the use of TIFFReadEncodedStrip()/TIFFReadEncodedTile() when the user can provide the buffer for the input data, for example when he wants to avoid libtiff to read the strile offset/count values from the [Strip|Tile][Offsets/ByteCounts] array. inbuf content must be writable (if bit reversal is needed) Returns 1 in case of success, 0 otherwise.

**Native result:** `int`.

**Call shape [`TIFFReadFromUserBuffer`](../image.lm2#L81692):**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1661)

Source: [tif_read.c:1652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1652) · [tiffio.h:576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L576)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

--: EXIF-GPS custom directory reading as another special case of custom IFD.

**Native result:** `int`.

**Call shape [`TIFFReadGPSDirectory`](../image.lm2#L81409):**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirread.c:5568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5568)

Source: [tif_dirread.c:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirread.c#L5565) · [tiffio.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L396)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Width in pixels of the requested RGBA raster. † |
| `arg3` | `uint32_t` | Height in pixels of the requested RGBA raster. † |
| `arg4` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |
| `arg5` | `int` | Whether decoding stops when an error is encountered. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBAImage ( TIFF * , uint32_t , uint32_t , uint32_t * , int )
```

Read the specified image into an ABGR-format raster. Use bottom left origin for raster by default.

**Native result:** `int`.

**Call shape [`TIFFReadRGBAImage`](../image.lm2#L81800):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-659)

Source: [tif_getimage.c:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L655) · [tiffio.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L479) · [tif_getimage.c:659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Width in pixels of the requested RGBA raster. † |
| `arg3` | `uint32_t` | Height in pixels of the requested RGBA raster. † |
| `arg4` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |
| `arg5` | `int` | Requested TIFF orientation of the output raster. † |
| `arg6` | `int` | Whether decoding stops when an error is encountered. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBAImageOriented ( TIFF * , uint32_t , uint32_t , uint32_t * , int , int )
```

Read the specified image into an ABGR-format rastertaking in account specified orientation.

**Native result:** `int`.

**Call shape [`TIFFReadRGBAImageOriented`](../image.lm2#L81838):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-634)

Source: [tif_getimage.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L630) · [tiffio.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L480) · [tif_getimage.c:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `arg3` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBAStrip ( TIFF * , uint32_t , uint32_t * )
```

Read a whole strip off data from the file, and convert to RGBA form. If this is the last strip, then it will only contain the portion of the strip that is actually within the image space. The result is organized in bottom to top form.

**Native result:** `int`.

**Call shape [`TIFFReadRGBAStrip`](../image.lm2#L81732):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3426)

Source: [tif_getimage.c:3419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3419) · [tiffio.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L484) · [tif_getimage.c:3426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cd8b457c903fdcb0"></a>
## `TIFFReadRGBAStripExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `arg3` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |
| `stop_on_error` | `int` | Whether decoding stops when an error is encountered. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBAStripExt ( TIFF * , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Call shape [`TIFFReadRGBAStripExt`](../image.lm2#L81748):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

Source: [tiffio.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L486) · [tif_getimage.c:3432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Image column used to select the tile. † |
| `arg3` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `arg4` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBATile ( TIFF * , uint32_t , uint32_t , uint32_t * )
```

Read a whole tile off data from the file, and convert to RGBA form. The returned RGBA data is organized from bottom to top of tile, and may include zeroed areas if the tile extends off the image.

**Native result:** `int`.

**Call shape [`TIFFReadRGBATile`](../image.lm2#L81781):**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3501)

Source: [tif_getimage.c:3495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3495) · [tiffio.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L485) · [tif_getimage.c:3501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3501)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8e58091c671188f5"></a>
## `TIFFReadRGBATileExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | Image column used to select the tile. † |
| `arg3` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `arg4` | `@uint32_t` | Output raster of packed 32-bit RGBA pixels. † |
| `stop_on_error` | `int` | Whether decoding stops when an error is encountered. † |

**LMX result type:** `int`.

```c
extern int TIFFReadRGBATileExt ( TIFF * , uint32_t , uint32_t , uint32_t * , int stop_on_error )
```

**Native result:** `int`.

**Call shape [`TIFFReadRGBATileExt`](../image.lm2#L81817):**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

Source: [tiffio.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L488) · [tif_getimage.c:3507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_getimage.c#L3507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |
| `buf` | `@` | Destination buffer receiving the requested strip or tile data. † |
| `size` | `tmsize_t` | Maximum number of bytes to read or decode; -1 requests the full strip or tile. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFReadRawStrip ( TIFF * tif , uint32_t strip , void * buf , tmsize_t size )
```

Read a strip of data from the file.

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadRawStrip`](../image.lm2#L81591):**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-775)

Source: [tif_read.c:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L772) · [tiffio.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L570)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tile` | `uint32_t` | Tile index identifying the tile to access. † |
| `buf` | `@` | Destination buffer receiving the requested strip or tile data. † |
| `size` | `tmsize_t` | Maximum number of bytes to read or decode; -1 requests the full strip or tile. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFReadRawTile ( TIFF * tif , uint32_t tile , void * buf , tmsize_t size )
```

Read a tile of data from the file.

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadRawTile`](../image.lm2#L81641):**

```lm2
image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1260)

Source: [tif_read.c:1257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1257) · [tiffio.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L574)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_532880442c2a0dc9"></a>
## `TIFFReadScanline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `buf` | `@` | Destination buffer receiving the decoded scanline or tile. † |
| `row` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `sample` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `int`.

```c
extern int TIFFReadScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Call shape [`TIFFReadScanline`](../image.lm2#L81276):**

```lm2
image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-489)

Source: [tiffio.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `buf` | `@` | Destination buffer receiving the decoded scanline or tile. † |
| `x` | `uint32_t` | Horizontal pixel coordinate used to select the tile. † |
| `y` | `uint32_t` | Vertical pixel coordinate used to select the tile. † |
| `z` | `uint32_t` | Depth coordinate used to select the tile in a volumetric image. † |
| `s` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFReadTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Read and decompress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadTile`](../image.lm2#L81305):**

```lm2
image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_read.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1026)

Source: [tif_read.c:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_read.c#L1022) · [tiffio.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L562)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |
| `arg2` | `const_char_ptr` | Human-readable name registered for the compression codec. † |
| `arg3` | `TIFFInitMethod` | Codec initialization callback. † |

**LMX result type:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Native result:** `TIFFCodec *`.

**Call shape [`TIFFRegisterCODEC`](../image.lm2#L82061):**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

Source: [tiffio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L317) · [tif_compress.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_141fc35b342c54e2"></a>
## `TIFFReverseBits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `@uint8_t` | Byte buffer whose bit order is reversed in place within each byte. † |
| `n` | `tmsize_t` | Number of bytes to process. † |

```c
extern void TIFFReverseBits ( uint8_t * cp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFReverseBits`](../image.lm2#L82037):**

```lm2
image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-310)

Source: [tiffio.h:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

Similar to TIFFWriteDirectory(), but if the directory has already been written once, it is relocated to the end of the file, in case it has changed in size. Note that this will result in the loss of the previously used directory space.

**Native result:** `int`.

**Call shape [`TIFFRewriteDirectory`](../image.lm2#L82297):**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-482)

Source: [tif_dirwrite.c:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L476) · [tiffio.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L459) · [tif_dirwrite.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L482)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_041f379714864404"></a>
## `TIFFScanlineSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFScanlineSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFScanlineSize`](../image.lm2#L82430):**

```lm2
image\tiff\libtiff\TIFFScanlineSize(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-377)

Source: [tiffio.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

Return the number of bytes to read/write in a call to one of the scanline-oriented i/o routines. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The ScanlineSize in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling.

**Native result:** `uint64_t`.

**Call shape [`TIFFScanlineSize64`](../image.lm2#L82480):**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-291)

Source: [tif_strip.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L281) · [tiffio.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L397)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@` | Application pointer stored in the named client-information entry. † |
| `arg3` | `const_char_ptr` | Name identifying a client-information entry on this TIFF handle. † |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Native result:** `void`.

**Call shape [`TIFFSetClientInfo`](../image.lm2#L81235):**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

Source: [tiffio.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L382) · [tif_extension.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_extension.c#L78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `thandle_t` | Replacement client I/O handle stored in the TIFF object. † |

**LMX result type:** `thandle_t`.

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

Set open file's clientdata, and return previous value.

**Native result:** `thandle_t`.

**Call shape [`TIFFSetClientdata`](../image.lm2#L81389):**

```lm2
image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-840)

Source: [tif_open.c:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L837) · [tiffio.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L418) · [tif_open.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `tdir_t` | Zero-based directory index to make current. † |

**LMX result type:** `int`.

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

Set the n-th directory as the current directory. NB: Directories are numbered starting at 0.

**Native result:** `int`.

**Call shape [`TIFFSetDirectory`](../image.lm2#L81368):**

```lm2
image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2094)

Source: [tif_dir.c:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2090) · [tiffio.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L450) · [tif_dir.c:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2094)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ee236d3c225a9e82"></a>
## `TIFFSetErrorHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Error or warning callback to install; a null callback disables that handler. † |

**LMX result type:** `TIFFErrorHandler`.

```c
extern TIFFErrorHandler TIFFSetErrorHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Call shape [`TIFFSetErrorHandler`](../image.lm2#L80536):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

Source: [tiffio.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L506) · [tif_error.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L32)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dc3f46e3ee5abb15"></a>
## `TIFFSetErrorHandlerExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Error or warning callback to install; a null callback disables that handler. † |

**LMX result type:** `TIFFErrorHandlerExt`.

```c
extern TIFFErrorHandlerExt TIFFSetErrorHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Call shape [`TIFFSetErrorHandlerExt`](../image.lm2#L80521):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

Source: [tiffio.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L507) · [tif_error.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_error.c#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab3690704a5f8f8a"></a>
## `TIFFSetField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
extern int TIFFSetField ( TIFF * , uint32_t , ... )
```

**Native result:** `int`.

**Call form `TIFFSetField`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_dir.c:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1167)

Source: [tiffio.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L453) · [tif_dir.c:1167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1167)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_char_ptr` | Replacement file name used by the TIFF handle. † |

**LMX result type:** `const_char_ptr`.

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

Set the file name.

**Native result:** `const char *`.

**Call shape [`TIFFSetFileName`](../image.lm2#L81139):**

```lm2
image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-810)

Source: [tif_open.c:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L807) · [tiffio.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L497) · [tif_open.c:810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L810)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Replacement file descriptor stored in the TIFF handle. † |

**LMX result type:** `int`.

```c
extern int TIFFSetFileno ( TIFF * , int )
```

Set open file's I/O descriptor, and return previous value.

**Native result:** `int`.

**Call shape [`TIFFSetFileno`](../image.lm2#L81174):**

```lm2
image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-825)

Source: [tif_open.c:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L822) · [tiffio.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L416) · [tif_open.c:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L825)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Replacement low-level file access mode. † |

**LMX result type:** `int`.

```c
extern int TIFFSetMode ( TIFF * , int )
```

Return read/write mode.

**Native result:** `int`.

**Call shape [`TIFFSetMode`](../image.lm2#L81181):**

```lm2
image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-855)

Source: [tif_open.c:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L852) · [tiffio.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L420) · [tif_open.c:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_open.c#L855)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint64_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

Set the current directory to be the directory located at the specified file offset. This interface is used mainly to access directories linked with the SubIFD tag (e.g. thumbnail images).

**Native result:** `int`.

**Call shape [`TIFFSetSubDirectory`](../image.lm2#L81928):**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2190)

Source: [tif_dir.c:2184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2184) · [tiffio.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L451) · [tif_dir.c:2190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2190)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0e36a2e402132539"></a>
## `TIFFSetTagExtender`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFExtendProc` | Callback that registers additional TIFF fields when a directory is initialized. † |

**LMX result type:** `TIFFExtendProc`.

```c
extern TIFFExtendProc TIFFSetTagExtender ( TIFFExtendProc )
```

**Native result:** `TIFFExtendProc`.

**Call shape [`TIFFSetTagExtender`](../image.lm2#L80561):**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

Source: [tiffio.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L556) · [tif_dir.c:1716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1716)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_687c3e87744108ea"></a>
## `TIFFSetWarningHandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandler` | Error or warning callback to install; a null callback disables that handler. † |

**LMX result type:** `TIFFErrorHandler`.

```c
extern TIFFErrorHandler TIFFSetWarningHandler ( TIFFErrorHandler )
```

**Native result:** `TIFFErrorHandler`.

**Call shape [`TIFFSetWarningHandler`](../image.lm2#L80541):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

Source: [tiffio.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L508) · [tif_warning.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L32)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_98db305019e654b9"></a>
## `TIFFSetWarningHandlerExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFErrorHandlerExt` | Error or warning callback to install; a null callback disables that handler. † |

**LMX result type:** `TIFFErrorHandlerExt`.

```c
extern TIFFErrorHandlerExt TIFFSetWarningHandlerExt ( TIFFErrorHandlerExt )
```

**Native result:** `TIFFErrorHandlerExt`.

**Call shape [`TIFFSetWarningHandlerExt`](../image.lm2#L80526):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

Source: [tiffio.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L509) · [tif_warning.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `off` | `toff_t` | File byte offset where subsequent encoded data is written. † |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

Set the current write offset. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.

**Native result:** `void`.

**Call shape [`TIFFSetWriteOffset`](../image.lm2#L81421):**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1022)

Source: [tif_write.c:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L1016) · [tiffio.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a27f26c3b2c3576"></a>
## `TIFFSetupStrips`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFSetupStrips ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFSetupStrips`](../image.lm2#L82302):**

```lm2
image\tiff\libtiff\TIFFSetupStrips(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-587)

Source: [tiffio.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L442)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41e4d8a19c0c0dc0"></a>
## `TIFFStripSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFStripSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFStripSize`](../image.lm2#L82435):**

```lm2
image\tiff\libtiff\TIFFStripSize(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-238)

Source: [tiffio.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

Compute the # bytes in a (row-aligned) strip.

Note that if RowsPerStrip is larger than the
recorded ImageLength, then the strip size is
truncated to reflect the actual space required
to hold the strip.

**Native result:** `uint64_t`.

**Call shape [`TIFFStripSize64`](../image.lm2#L82486):**

```lm2
image\tiff\libtiff\TIFFStripSize64(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-230)

Source: [tif_strip.c:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L222) · [tiffio.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L401)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c75172a049f460f0"></a>
## `TIFFSwabArrayOfDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dp` | `@double` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of array elements whose byte order is reversed. † |

```c
extern void TIFFSwabArrayOfDouble ( double * dp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfDouble`](../image.lm2#L81953):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-222)

Source: [tiffio.h:601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L601)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_484c1f4b618834e4"></a>
## `TIFFSwabArrayOfFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@float` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of array elements whose byte order is reversed. † |

```c
extern void TIFFSwabArrayOfFloat ( float * fp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfFloat`](../image.lm2#L81993):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-180)

Source: [tiffio.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L600)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e4ee8b9e92d256d7"></a>
## `TIFFSwabArrayOfLong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lp` | `@uint32_t` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of array elements whose byte order is reversed. † |

```c
extern void TIFFSwabArrayOfLong ( uint32_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfLong`](../image.lm2#L82015):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-117)

Source: [tiffio.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L598)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_516882ab55283a80"></a>
## `TIFFSwabArrayOfLong8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lp` | `@uint64_t` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of array elements whose byte order is reversed. † |

```c
extern void TIFFSwabArrayOfLong8 ( uint64_t * lp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfLong8`](../image.lm2#L82026):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-138)

Source: [tiffio.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9d52ebecbf3326b4"></a>
## `TIFFSwabArrayOfShort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `wp` | `@uint16_t` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of array elements whose byte order is reversed. † |

```c
extern void TIFFSwabArrayOfShort ( uint16_t * wp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfShort`](../image.lm2#L82004):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-81)

Source: [tiffio.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L596)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_227d656ebd7432f7"></a>
## `TIFFSwabArrayOfTriples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tp` | `@uint8_t` | Value or array whose byte order is reversed in place. † |
| `n` | `tmsize_t` | Number of three-byte elements whose first and third bytes are exchanged. † |

```c
extern void TIFFSwabArrayOfTriples ( uint8_t * tp , tmsize_t n )
```

**Native result:** `void`.

**Call shape [`TIFFSwabArrayOfTriples`](../image.lm2#L82047):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

Source: [tiffio.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L597) · [tif_swab.c:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L99)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cf72dd17e4edf009"></a>
## `TIFFSwabDouble`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@double` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabDouble ( double * )
```

**Native result:** `void`.

**Call shape [`TIFFSwabDouble`](../image.lm2#L82618):**

```lm2
image\tiff\libtiff\TIFFSwabDouble(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

Source: [tiffio.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L595) · [tif_swab.c:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L201)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e2b5499b719023a9"></a>
## `TIFFSwabFloat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@float` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabFloat ( float * )
```

**Native result:** `void`.

**Call shape [`TIFFSwabFloat`](../image.lm2#L82627):**

```lm2
image\tiff\libtiff\TIFFSwabFloat(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

Source: [tiffio.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L594) · [tif_swab.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0b8054fd0565a9de"></a>
## `TIFFSwabLong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint32_t` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabLong ( uint32_t * )
```

**Native result:** `void`.

**Call shape [`TIFFSwabLong`](../image.lm2#L82646):**

```lm2
image\tiff\libtiff\TIFFSwabLong(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

Source: [tiffio.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L592) · [tif_swab.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4173a3c9b4de31e9"></a>
## `TIFFSwabLong8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint64_t` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabLong8 ( uint64_t * )
```

**Native result:** `void`.

**Call shape [`TIFFSwabLong8`](../image.lm2#L82655):**

```lm2
image\tiff\libtiff\TIFFSwabLong8(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

Source: [tiffio.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L593) · [tif_swab.c:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint16_t` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabShort ( uint16_t * )
```

TIFF Library Bit & Byte Swapping Support.

XXX We assume short = 16-bits and long = 32-bits XXX

**Native result:** `void`.

**Call shape [`TIFFSwabShort`](../image.lm2#L82637):**

```lm2
image\tiff\libtiff\TIFFSwabShort(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-33)

Source: [tif_swab.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L25) · [tiffio.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L591) · [tif_swab.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_swab.c#L33)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8b7337419c298b30"></a>
## `TIFFTileRowSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFTileRowSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFTileRowSize`](../image.lm2#L82440):**

```lm2
image\tiff\libtiff\TIFFTileRowSize(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-215)

Source: [tiffio.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

Compute the # bytes in each row of a tile.

**Native result:** `uint64_t`.

**Call shape [`TIFFTileRowSize64`](../image.lm2#L82492):**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-178)

Source: [tif_tile.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L175) · [tiffio.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L407)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3d03e38144f0933"></a>
## `TIFFTileSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFTileSize ( TIFF * tif )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFTileSize`](../image.lm2#L82445):**

```lm2
image\tiff\libtiff\TIFFTileSize(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-246)

Source: [tiffio.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L410)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

Compute the # bytes in a row-aligned tile.

**Native result:** `uint64_t`.

**Call shape [`TIFFTileSize64`](../image.lm2#L82498):**

```lm2
image\tiff\libtiff\TIFFTileSize64(input_tif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-242)

Source: [tif_tile.c:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L239) · [tiffio.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L409)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_465110cddc65ee67"></a>
## `TIFFUnRegisterCODEC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFCodec` | Codec registration returned by TIFFRegisterCODEC and now removed. † |

```c
extern void TIFFUnRegisterCODEC ( TIFFCodec * )
```

**Native result:** `void`.

**Call shape [`TIFFUnRegisterCODEC`](../image.lm2#L82524):**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

Source: [tiffio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L318) · [tif_compress.c:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_compress.c#L256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `tdir_t` | One-based directory number to unlink from the main directory chain. † |

**LMX result type:** `int`.

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

Unlink the specified directory from the directory chain. Note: First directory starts with number dirn=1. This is different to TIFFSetDirectory() where the first directory starts with zero.

**Native result:** `int`.

**Call shape [`TIFFUnlinkDirectory`](../image.lm2#L81376):**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2274)

Source: [tif_dir.c:2268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2268) · [tiffio.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L452) · [tif_dir.c:2274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L2274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |

**LMX result type:** `int`.

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

Clear the contents of the field in the internal structure.

**Native result:** `int`.

**Call shape [`TIFFUnsetField`](../image.lm2#L81449):**

```lm2
image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1181)

Source: [tif_dir.c:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1178) · [tiffio.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L455) · [tif_dir.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tag` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int TIFFVGetField ( TIFF * tif , uint32_t tag , va_list ap )
```

Like TIFFGetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

**Native result:** `int`.

**Call shape [`TIFFVGetField`](../image.lm2#L81906):**

```lm2
image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1624)

Source: [tif_dir.c:1618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1618) · [tiffio.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L389)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tag` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `ap` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int TIFFVGetFieldDefaulted ( TIFF * tif , uint32_t tag , va_list ap )
```

Like TIFFGetField, but return any default value if the tag is not present in the directory.

NB:	We use the value in the directory, rather than
explicit values so that defaults exist only one
place in the library -- in TIFFDefaultDirectory.

**Native result:** `int`.

**Call shape [`TIFFVGetFieldDefaulted`](../image.lm2#L81914):**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_aux.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-308)

Source: [tif_aux.c:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_aux.c#L300) · [tiffio.h:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `arg3` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
extern int TIFFVSetField ( TIFF * , uint32_t , va_list )
```

Like TIFFSetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

**Native result:** `int`.

**Call shape [`TIFFVSetField`](../image.lm2#L81891):**

```lm2
image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1226)

Source: [tif_dir.c:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1220) · [tiffio.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L454) · [tif_dir.c:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dir.c#L1226)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_58e8ca0381008125"></a>
## `TIFFVStripSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFVStripSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFVStripSize`](../image.lm2#L81471):**

```lm2
image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-176)

Source: [tiffio.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

Compute the # bytes in a variable height, row-aligned strip.

**Native result:** `uint64_t`.

**Call shape [`TIFFVStripSize64`](../image.lm2#L81489):**

```lm2
image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_strip.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-171)

Source: [tif_strip.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_strip.c#L168) · [tiffio.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L405)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c80a3d2af5e14b65"></a>
## `TIFFVTileSize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFVTileSize ( TIFF * tif , uint32_t nrows )
```

**Native result:** `tmsize_t`.

**Call shape [`TIFFVTileSize`](../image.lm2#L81477):**

```lm2
image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-231)

Source: [tiffio.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L412)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

Compute the # bytes in a variable length, row-aligned tile.

**Native result:** `uint64_t`.

**Call shape [`TIFFVTileSize64`](../image.lm2#L81496):**

```lm2
image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_tile.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-226)

Source: [tif_tile.c:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_tile.c#L223) · [tiffio.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L411)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg2` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarning`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

Source: [tiffio.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L502) · [tif_warning.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Client handle supplied to the extended diagnostic handler. † |
| `arg2` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg3` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarningExt`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

Source: [tiffio.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L504) · [tif_warning.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const_char_ptr` | Module name prepended to the diagnostic message. † |
| `arg3` | `const_char_ptr` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarningExtR`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

Source: [tiffio.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L511) · [tif_warning.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_warning.c#L80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `bp` | `@` | Caller-provided raw-data buffer, or null to allocate a buffer in the library. † |
| `size` | `tmsize_t` | Size in bytes of the raw-data buffer. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteBufferSetup ( TIFF * tif , void * bp , tmsize_t size )
```

Setup the raw data buffer used for encoding.

**Native result:** `int`.

**Call shape [`TIFFWriteBufferSetup`](../image.lm2#L81260):**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-713)

Source: [tif_write.c:710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L710) · [tiffio.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L441)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Whether the caller intends to write tiles rather than strips or scanlines. † |
| `arg3` | `const_char_ptr` | Caller module name used in validation error messages. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

Verify file is writable and that the directory information is setup properly. In doing the latter we also "freeze" the state of the directory so that important information is not changed.

**Native result:** `int`.

**Call shape [`TIFFWriteCheck`](../image.lm2#L81208):**

```lm2
image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-641)

Source: [tif_write.c:635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L635) · [tiffio.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L443) · [tif_write.c:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L641)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4d69ea5273519ed3"></a>
## `TIFFWriteCustomDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@uint64_t` | Output location receiving the file byte offset of the written directory. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteCustomDirectory ( TIFF * , uint64_t * )
```

**Native result:** `int`.

**Call shape [`TIFFWriteCustomDirectory`](../image.lm2#L81355):**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

Source: [tiffio.h:457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L457) · [tif_dirwrite.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteDirectory ( TIFF * )
```

Write the contents of the current directory to the specified file. This routine doesn't handle overwriting a directory with auxiliary storage that's been changed.

**Native result:** `int`.

**Call shape [`TIFFWriteDirectory`](../image.lm2#L82309):**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-238)

Source: [tif_dirwrite.c:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L232) · [tiffio.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L456) · [tif_dirwrite.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_dirwrite.c#L238)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |
| `data` | `@` | Buffer containing strip or tile data to write; encoded-write calls compress this input. † |
| `cc` | `tmsize_t` | Number of input bytes to write or encode. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteEncodedStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Encode the supplied data and write it to the specified strip.

NB: Image length must be setup before writing.

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteEncodedStrip`](../image.lm2#L81607):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-249)

Source: [tif_write.c:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L243) · [tiffio.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L579)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tile` | `uint32_t` | Tile index identifying the tile to access. † |
| `data` | `@` | Buffer containing strip or tile data to write; encoded-write calls compress this input. † |
| `cc` | `tmsize_t` | Number of input bytes to write or encode. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteEncodedTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Encode the supplied data and write it to the specified tile. There must be space for the data. The function clamps individual writes to a tile to the tile size, but does not (and can not) check that multiple writes to the same tile do not write more than tile size data.

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteEncodedTile`](../image.lm2#L81659):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-448)

Source: [tif_write.c:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L436) · [tiffio.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L583)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |
| `data` | `@` | Buffer containing strip or tile data to write; encoded-write calls compress this input. † |
| `cc` | `tmsize_t` | Number of input bytes to write or encode. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteRawStrip ( TIFF * tif , uint32_t strip , void * data , tmsize_t cc )
```

Write the supplied data to the specified strip.

NB: Image length must be setup before writing.

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteRawStrip`](../image.lm2#L81616):**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-362)

Source: [tif_write.c:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L357) · [tiffio.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L581)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `tile` | `uint32_t` | Tile index identifying the tile to access. † |
| `data` | `@` | Buffer containing strip or tile data to write; encoded-write calls compress this input. † |
| `cc` | `tmsize_t` | Number of input bytes to write or encode. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteRawTile ( TIFF * tif , uint32_t tile , void * data , tmsize_t cc )
```

Write the supplied data to the specified strip. There must be space for the data; we don't check if strips overlap!

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteRawTile`](../image.lm2#L81669):**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-567)

Source: [tif_write.c:558](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L558) · [tiffio.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L585)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9ebf776d5177c96c"></a>
## `TIFFWriteScanline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `buf` | `@` | Buffer containing the scanline or tile pixels to encode and write. † |
| `row` | `uint32_t` | Image row used to select the scanline, strip, or tile. † |
| `sample` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteScanline ( TIFF * tif , void * buf , uint32_t row , uint16_t sample )
```

**Native result:** `int`.

**Call shape [`TIFFWriteScanline`](../image.lm2#L81284):**

```lm2
image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-47)

Source: [tiffio.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `buf` | `@` | Buffer containing the scanline or tile pixels to encode and write. † |
| `x` | `uint32_t` | Horizontal pixel coordinate used to select the tile. † |
| `y` | `uint32_t` | Vertical pixel coordinate used to select the tile. † |
| `z` | `uint32_t` | Depth coordinate used to select the tile in a volumetric image. † |
| `s` | `uint16_t` | Sample-plane index for planar-separate image data. † |

**LMX result type:** `tmsize_t`.

```c
extern tmsize_t TIFFWriteTile ( TIFF * tif , void * buf , uint32_t x , uint32_t y , uint32_t z , uint16_t s )
```

Write and compress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteTile`](../image.lm2#L81316):**

```lm2
image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_write.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-421)

Source: [tif_write.c:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_write.c#L417) · [tiffio.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L564)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Initialized XYZ-to-RGB display conversion state. † |
| `arg2` | `float` | Input CIE X tristimulus component. † |
| `arg3` | `float` | Input CIE Y tristimulus component. † |
| `arg4` | `float` | Input CIE Z tristimulus component. † |
| `arg5` | `@uint32_t` | Output location receiving the red component. † |
| `arg6` | `@uint32_t` | Output location receiving the green component. † |
| `arg7` | `@uint32_t` | Output location receiving the blue component. † |

```c
extern void TIFFXYZToRGB ( TIFFCIELabToRGB * , float , float , float , uint32_t * , uint32_t * , uint32_t * )
```

Convert color value from the XYZ space to RGB.

**Native result:** `void`.

**Call shape [`TIFFXYZToRGB`](../image.lm2#L80931):**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-89)

Source: [tif_color.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L86) · [tiffio.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L641) · [tif_color.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L89)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFYCbCrToRGB` | Caller-provided conversion state and associated table storage to initialize. † |
| `arg2` | `@float` | Red, green, and blue luma coefficients used for the YCbCr conversion. † |
| `arg3` | `@float` | Reference black and white values for Y, Cb, and Cr. † |

**LMX result type:** `int`.

```c
extern int TIFFYCbCrToRGBInit ( TIFFYCbCrToRGB * , float * , float * )
```

Initialize the YCbCr->RGB conversion tables. The conversion is done according to the 6.0 spec:

R = Y + Cr*(2 - 2*LumaRed)
B = Y + Cb*(2 - 2*LumaBlue)
G =   Y
- LumaBlue*Cb*(2-2*LumaBlue)/LumaGreen
- LumaRed*Cr*(2-2*LumaRed)/LumaGreen

To avoid floating point arithmetic the fractional constants that
come out of the equations are represented as fixed point values
in the range 0...2^16.  We also eliminate multiplications by
pre-calculating possible values indexed by Cb and Cr (this code
assumes conversion is being done for 8-bit samples).

**Native result:** `int`.

**Call shape [`TIFFYCbCrToRGBInit`](../image.lm2#L81079):**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-251)

Source: [tif_color.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L235) · [tiffio.h:644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L644) · [tif_color.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_03f7623eee27e85d"></a>
## `TIFFYCbCrtoRGB`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFYCbCrToRGB` | Initialized YCbCr-to-RGB conversion state. † |
| `arg2` | `uint32_t` | Input Y luma sample. † |
| `arg3` | `int32_t` | Input blue-difference chroma sample. † |
| `arg4` | `int32_t` | Input red-difference chroma sample. † |
| `arg5` | `@uint32_t` | Output location receiving the red component. † |
| `arg6` | `@uint32_t` | Output location receiving the green component. † |
| `arg7` | `@uint32_t` | Output location receiving the blue component. † |

```c
extern void TIFFYCbCrtoRGB ( TIFFYCbCrToRGB * , uint32_t , int32_t , int32_t , uint32_t * , uint32_t * , uint32_t * )
```

**Native result:** `void`.

**Call shape [`TIFFYCbCrtoRGB`](../image.lm2#L81100):**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

Source: [tiffio.h:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L645) · [tif_color.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_color.c#L199)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_34f84cf4f4f0c972"></a>
## `XYZtoRGB24`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@float` | Input array of three CIE XYZ tristimulus values. † |
| `arg2` | `@uint8_t` | Output array receiving three 8-bit RGB components. † |

```c
extern void XYZtoRGB24 ( float * , uint8_t * )
```

**Native result:** `void`.

**Call shape [`XYZtoRGB24`](../image.lm2#L81982):**

```lm2
image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

Source: [tiffio.h:618](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L618) · [tif_luv.c:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L858)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1487229d27c7dc59"></a>
## `uv_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@double` | Output location receiving the decoded u-prime chromaticity coordinate. † |
| `arg2` | `@double` | Output location receiving the decoded v-prime chromaticity coordinate. † |
| `arg3` | `int` | Quantized chromaticity index to decode. † |

**LMX result type:** `int`.

```c
extern int uv_decode ( double * , double * , int )
```

**Native result:** `int`.

**Call shape [`uv_decode`](../image.lm2#L81942):**

```lm2
image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

Source: [tiffio.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L619) · [tif_luv.c:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L993)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1d060f56690b4b9b"></a>
## `uv_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `double` | Input CIE u-prime chromaticity coordinate to encode. † |
| `arg2` | `double` | Input CIE v-prime chromaticity coordinate to encode. † |
| `arg3` | `int` | SGILOG encoding method selecting dithering or nondithered quantization. † |

**LMX result type:** `int`.

```c
extern int uv_encode ( double , double , int )
```

**Native result:** `int`.

**Call shape [`uv_encode`](../image.lm2#L80861):**

```lm2
image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

Source: [tiffio.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tiffio.h#L631) · [tif_luv.c:962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libtiff/libtiff/tif_luv.c#L962)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)
