# knowledge_extra:libtiff — method reference

Pinned source version: `4.7.2`. License: TIFF permissive license and Berkeley permissive notices with acknowledgment requirement for LZW; port/getopt BSD-3-Clause.

<a id="example"></a>
## LMX example · `LogL10toY`

TIFF LogL10 reserves code zero for black. Convert that code to linear luminance.

```lm2
BlackLuminance:
    return: double
    run:
        int: sample := 0
        return: image\tiff\libtiff\LogL10toY(sample)
```

The result is 0.0. The reserved code is distinct from the positive levels of the logarithmic scale.

[`LogL10toY`](#method-capi_a5bc24f63861b7ce)

## Practical examples

- [Read a TIFF scanline](#scenario-more_data_tiff_scanline)

## Function examples

[`LogL16toY`](#worked-capi_4fca2cdd7ed0edba) · [`TIFFDataWidth`](#worked-capi_b8fc4b2cb6320a09) · [`TIFFFileno`](#worked-capi_8529c80af56ed092) · [`TIFFFlush`](#worked-capi_f6195af5dbe83e48)

[`TIFFGetSeekProc`](#worked-capi_c19e78d8cd579d7f) · [`TIFFGetStrileByteCount`](#worked-capi_415a7315472816f7) · [`TIFFGetStrileOffset`](#worked-capi_7875a8ce1a075a56) · [`TIFFGetTagListCount`](#worked-capi_1b9d32b0a518e2f2)

[`TIFFGetVersion`](#worked-capi_e431c40c18f4fcd4) · [`TIFFGetWriteProc`](#worked-capi_d7db1f3e93a3fddb) · [`TIFFIsTiled`](#worked-capi_79772dcd77b41f63) · [`TIFFRasterScanlineSize`](#worked-capi_3d3392e9d73b2725)

[`TIFFReadDirectory`](#worked-capi_e9f0444ab9f7c29e) · [`TIFFReadRGBAStrip`](#worked-capi_4c9231f42126911b) · [`TIFFReadRawStrip`](#worked-capi_0a2a4603f90c33ba) · [`TIFFTileSize64`](#worked-capi_1f5dab2d7c1602eb)

[`TIFFWriteDirectory`](#worked-capi_a919531025ef3d06) · [`TIFFWriteRawStrip`](#worked-capi_dcf0dd20aa8c5a8c) · [`TIFFWriteRawTile`](#worked-capi_9c328cc646a8e45b) · [`uv_decode`](#worked-capi_1487229d27c7dc59)

[`uv_encode`](#worked-capi_1d060f56690b4b9b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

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

**Call shape [`LogL10fromY`](../image.lm2#L79511):**

```lm2
image\tiff\libtiff\LogL10fromY(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

Source: [tiffio.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-630) · [LMX adapter: image.lm2:79504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79504) · [tif_luv.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-888)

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

Expected result — `0.0`.

**Call shape [`LogL10toY`](../image.lm2#L79387):**

```lm2
image\tiff\libtiff\LogL10toY(input_arg1)
```

**C implementation:** [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

Source: [tiffio.h:617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-617) · [LMX adapter: image.lm2:79382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79382) · [tif_luv.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-878)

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

**Call shape [`LogL16fromY`](../image.lm2#L79517):**

```lm2
image\tiff\libtiff\LogL16fromY(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

Source: [tiffio.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-629) · [LMX adapter: image.lm2:79504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79504) · [tif_luv.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-810)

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

**Call shape [`LogL16toY`](../image.lm2#L79392):**

```lm2
image\tiff\libtiff\LogL16toY(input_arg1)
```

<a id="worked-capi_4fca2cdd7ed0edba"></a>
**LMX example · `LogL16toY`**

Measure how far the result of `LogL16toY` lies from `reference`.

```lm2
double:
    observed := image\tiff\libtiff\LogL16toY(inputInt1)
    difference := observed - reference
```

The sign gives the direction. For 2.5 and 2 the difference is 0.5.

**C implementation:** [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

Source: [tiffio.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-616) · [LMX adapter: image.lm2:79382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79382) · [tif_luv.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-796)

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

**Call shape [`LogLuv24fromXYZ`](../image.lm2#L80577):**

```lm2
image\tiff\libtiff\LogLuv24fromXYZ(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

Source: [tiffio.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-632) · [LMX adapter: image.lm2:80570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80570) · [tif_luv.c:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1057)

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

**Call shape [`LogLuv24toXYZ`](../image.lm2#L80684):**

```lm2
image\tiff\libtiff\LogLuv24toXYZ(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

Source: [tiffio.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-620) · [LMX adapter: image.lm2:80678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80678) · [tif_luv.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1027)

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

**Call shape [`LogLuv32fromXYZ`](../image.lm2#L80583):**

```lm2
image\tiff\libtiff\LogLuv32fromXYZ(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

Source: [tiffio.h:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-633) · [LMX adapter: image.lm2:80570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80570) · [tif_luv.c:1198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1198)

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

**Call shape [`LogLuv32toXYZ`](../image.lm2#L80690):**

```lm2
image\tiff\libtiff\LogLuv32toXYZ(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

Source: [tiffio.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-621) · [LMX adapter: image.lm2:80678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80678) · [tif_luv.c:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-1173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dca1c65fad6c17d4"></a>
## `TIFFAccessTagMethods`

* This provides read/write access to the TIFFTagMethods within the TIFF * structure to application code without giving access to the private * TIFF structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `@TIFFTagMethods`.

```c
extern TIFFTagMethods * TIFFAccessTagMethods ( TIFF * )
```

**Native result:** `TIFFTagMethods *`.

**Call shape [`TIFFAccessTagMethods`](../image.lm2#L80932):**

```lm2
image\tiff\libtiff\TIFFAccessTagMethods(input_arg1)
```

**C implementation:** [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-58)

Source: [tif_extension.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-53) · [tiffio.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-380) · [LMX adapter: image.lm2:80925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80925) · [tif_extension.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2a83eef3b8fde6e7"></a>
## `TIFFCIELabToRGBInit`

Allocate conversion state structures and make look_up tables for the Yr,Yb,Yg <=> r,g,b conversions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFCIELabToRGB` | Conversion state to initialize for CIELab/XYZ-to-RGB conversion. † |
| `arg2` | `const: @TIFFDisplay` | Display colorimetry and gamma parameters copied into the conversion state. † |
| `arg3` | `@float` | Reference-white CIE XYZ tristimulus values. † |

**LMX result type:** `int`.

```c
extern int TIFFCIELabToRGBInit ( TIFFCIELabToRGB * , const TIFFDisplay * , float * )
```

**Native result:** `int`.

**Call shape [`TIFFCIELabToRGBInit`](../image.lm2#L79578):**

```lm2
image\tiff\libtiff\TIFFCIELabToRGBInit(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-135)

Source: [tif_color.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-131) · [tiffio.h:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-637) · [LMX adapter: image.lm2:79568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79568) · [tif_color.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_600338a7ca3e5721"></a>
## `TIFFCIELabToXYZ`

Convert color value from the CIE L*a*b* 1976 space to CIE XYZ.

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

**Native result:** `void`.

**Call shape [`TIFFCIELabToXYZ`](../image.lm2#L79597):**

```lm2
image\tiff\libtiff\TIFFCIELabToXYZ(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-43)

Source: [tif_color.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-40) · [tiffio.h:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-639) · [LMX adapter: image.lm2:79583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79583) · [tif_color.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-43)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7d9a70488e0fc69"></a>
## `TIFFCheckTile`

Check an (x,y,z,s) coordinate against the image bounds.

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

**Native result:** `int`.

**Call shape [`TIFFCheckTile`](../image.lm2#L80472):**

```lm2
image\tiff\libtiff\TIFFCheckTile(input_tif input_x input_y input_z input_s)
```

**C implementation:** [tif_tile.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-109)

Source: [tif_tile.c:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-105) · [tiffio.h:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-559) · [LMX adapter: image.lm2:80460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5ee4b887845d9bf6"></a>
## `TIFFCheckpointDirectory`

Similar to TIFFWriteDirectory(), writes the directory out but leaves all data structures in memory so that it can be written again. This will make a partially written TIFF file readable before it is successfully completed/closed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCheckpointDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFCheckpointDirectory`](../image.lm2#L80807):**

```lm2
image\tiff\libtiff\TIFFCheckpointDirectory(input_arg1)
```

**C implementation:** [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-292)

Source: [tif_dirwrite.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-286) · [tiffio.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-458) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dirwrite.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-292)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dbb674a8e648e521"></a>
## `TIFFCleanup`

Auxiliary function to free the TIFF structure. Given structure will be completely freed, so you should save opened file handle and pointer to the close procedure in external variables before calling _TIFFCleanup(), if you will need these ones to close the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | A TIFF pointer. |

```c
extern void TIFFCleanup ( TIFF * tif )
```

**Native result:** `void`.

**Call shape [`TIFFCleanup`](../image.lm2#L81121):**

```lm2
image\tiff\libtiff\TIFFCleanup(input_tif)
```

**C implementation:** [tif_close.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-44)

Source: [tif_close.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-35) · [tiffio.h:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-384) · [LMX adapter: image.lm2:81114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81114)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_af73a2540ee87539"></a>
## `TIFFClientOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |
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

**Call shape [`TIFFClientOpen`](../image.lm2#L79431):**

```lm2
image\tiff\libtiff\TIFFClientOpen(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10)
```

**C implementation:** [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

Source: [tiffio.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-547) · [LMX adapter: image.lm2:79410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79410) · [tif_open.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-289)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3ef190a6aebffb71"></a>
## `TIFFClientOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |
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

**Call shape [`TIFFClientOpenExt`](../image.lm2#L79459):**

```lm2
image\tiff\libtiff\TIFFClientOpenExt(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_opts)
```

**C implementation:** [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

Source: [tiffio.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-551) · [LMX adapter: image.lm2:79436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79436) · [tif_open.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4cedcf31d41fe72"></a>
## `TIFFClientdata`

Return open file's clientdata.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `thandle_t`.

```c
extern thandle_t TIFFClientdata ( TIFF * )
```

**Native result:** `thandle_t`.

**Call shape [`TIFFClientdata`](../image.lm2#L80958):**

```lm2
image\tiff\libtiff\TIFFClientdata(input_arg1)
```

**C implementation:** [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-835)

Source: [tif_open.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-832) · [tiffio.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-417) · [LMX adapter: image.lm2:80952](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80952) · [tif_open.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-835)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_29dfd2be8f6a5fce"></a>
## `TIFFClose`

Close a previously opened TIFF file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | A TIFF pointer. |

```c
extern void TIFFClose ( TIFF * tif )
```

**Native result:** `void`.

**Call shape [`TIFFClose`](../image.lm2#L81127):**

```lm2
image\tiff\libtiff\TIFFClose(input_tif)
```

<details>
<summary>Details from the library documentation</summary>

TIFFClose closes a file that was previously opened with TIFFOpen().
Any buffered data are flushed to the file, including the contents of
the current directory (if modified); and all resources are reclaimed.

</details>

**C implementation:** [tif_close.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-155)

Source: [tif_close.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_close.c&lang=en#line-145) · [tiffio.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-385) · [LMX adapter: image.lm2:81114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81114)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_843d1824801f5d1f"></a>
## `TIFFComputeStrip`

Compute which strip a (row,sample) value is in.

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

**Native result:** `uint32_t`.

**Call shape [`TIFFComputeStrip`](../image.lm2#L80385):**

```lm2
image\tiff\libtiff\TIFFComputeStrip(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-35)

Source: [tif_strip.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-32) · [tiffio.h:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-566) · [LMX adapter: image.lm2:80375](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80375) · [tif_strip.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-35)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e7ff8f0f575ff3c8"></a>
## `TIFFComputeTile`

Compute which tile an (x,y,z,s) value is in.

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

**Native result:** `uint32_t`.

**Call shape [`TIFFComputeTile`](../image.lm2#L80488):**

```lm2
image\tiff\libtiff\TIFFComputeTile(input_tif input_x input_y input_z input_s)
```

**C implementation:** [tif_tile.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-35)

Source: [tif_tile.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-32) · [tiffio.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-557) · [LMX adapter: image.lm2:80476](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80476)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6bf1c0aec1268038"></a>
## `TIFFCreateCustomDirectory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @TIFFFieldArray` | Field-definition array describing the custom TIFF directory. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateCustomDirectory ( TIFF * , const TIFFFieldArray * )
```

**Native result:** `int`.

**Call shape [`TIFFCreateCustomDirectory`](../image.lm2#L79951):**

```lm2
image\tiff\libtiff\TIFFCreateCustomDirectory(input_arg1 input_arg2)
```

**C implementation:** [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

Source: [tiffio.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-446) · [LMX adapter: image.lm2:79944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79944) · [tif_dir.c:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1742)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23b071c619d9eab0"></a>
## `TIFFCreateDirectory`

Setup for a new directory. Should we automatically call TIFFWriteDirectory() if the current one is dirty?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFCreateDirectory`](../image.lm2#L80813):**

```lm2
image\tiff\libtiff\TIFFCreateDirectory(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

The newly created directory will not exist on the file till
TIFFWriteDirectory(), TIFFFlush() or TIFFClose() is called.

</details>

**C implementation:** [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1730)

Source: [tif_dir.c:1723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1723) · [tiffio.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-445) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dir.c:1730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1730)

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

**Call shape [`TIFFCreateEXIFDirectory`](../image.lm2#L80818):**

```lm2
image\tiff\libtiff\TIFFCreateEXIFDirectory(input_arg1)
```

**C implementation:** [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

Source: [tiffio.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-447) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dir.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_38b3ee78405a08cc"></a>
## `TIFFCreateGPSDirectory`

Creates the EXIF GPS custom directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFCreateGPSDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFCreateGPSDirectory`](../image.lm2#L80824):**

```lm2
image\tiff\libtiff\TIFFCreateGPSDirectory(input_arg1)
```

**C implementation:** [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1777)

Source: [tif_dir.c:1774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1774) · [tiffio.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-448) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dir.c:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_20a04f8ee4e0230f"></a>
## `TIFFCurrentDirOffset`

Return file offset of the current directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFCurrentDirOffset ( TIFF * )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFCurrentDirOffset`](../image.lm2#L80996):**

```lm2
image\tiff\libtiff\TIFFCurrentDirOffset(input_arg1)
```

**C implementation:** [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2260)

Source: [tif_dir.c:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2257) · [tiffio.h:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-437) · [LMX adapter: image.lm2:80990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80990) · [tif_dir.c:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_868688993e9bc2fe"></a>
## `TIFFCurrentDirectory`

Return index of the current directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tdir_t`.

```c
extern tdir_t TIFFCurrentDirectory ( TIFF * )
```

**Native result:** `tdir_t`.

**Call shape [`TIFFCurrentDirectory`](../image.lm2#L80942):**

```lm2
image\tiff\libtiff\TIFFCurrentDirectory(input_arg1)
```

**C implementation:** [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-876)

Source: [tif_open.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-873) · [tiffio.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-435) · [LMX adapter: image.lm2:80936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80936) · [tif_open.c:876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-876)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7887e78c9af88c88"></a>
## `TIFFCurrentRow`

Return current row being read/written.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentRow ( TIFF * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentRow`](../image.lm2#L80968):**

```lm2
image\tiff\libtiff\TIFFCurrentRow(input_arg1)
```

**C implementation:** [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-871)

Source: [tif_open.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-868) · [tiffio.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-434) · [LMX adapter: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962) · [tif_open.c:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-871)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_30d158839436359e"></a>
## `TIFFCurrentStrip`

Return current strip.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentStrip ( TIFF * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentStrip`](../image.lm2#L80974):**

```lm2
image\tiff\libtiff\TIFFCurrentStrip(input_arg1)
```

**C implementation:** [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-881)

Source: [tif_open.c:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-878) · [tiffio.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-438) · [LMX adapter: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962) · [tif_open.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-881)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_271b4d4a42e5ff5b"></a>
## `TIFFCurrentTile`

Return current tile.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFCurrentTile ( TIFF * tif )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFCurrentTile`](../image.lm2#L81067):**

```lm2
image\tiff\libtiff\TIFFCurrentTile(input_tif)
```

**C implementation:** [tif_open.c:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-886)

Source: [tif_open.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-883) · [tiffio.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-439) · [LMX adapter: image.lm2:81061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81061)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b8fc4b2cb6320a09"></a>
## `TIFFDataWidth`

table of tag datatype widths within TIFF file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `TIFFDataType` | TIFF data type whose storage width is requested. † |

**LMX result type:** `int`.

```c
extern int TIFFDataWidth ( TIFFDataType )
```

**Native result:** `int`.

**Call shape [`TIFFDataWidth`](../image.lm2#L79100):**

```lm2
image\tiff\libtiff\TIFFDataWidth(input_arg1)
```

<a id="worked-capi_b8fc4b2cb6320a09"></a>
**LMX example · `TIFFDataWidth`**

Compare the result of `TIFFDataWidth` with a threshold of 16, including the boundary.

```lm2
int:
    measured := image\tiff\libtiff\TIFFDataWidth(inputTIFFDataType1)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

Return size of TIFFDataType within TIFF-file in bytes

</details>

**C implementation:** [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-695)

Source: [tif_dirinfo.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-692) · [tiffio.h:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-588) · [LMX adapter: image.lm2:79094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79094) · [tif_dirinfo.c:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-695)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7f9680242e78a362"></a>
## `TIFFDefaultStripSize`

Compute a default strip size based on the image characteristics and a requested value. If the request is <1 then we choose a strip size according to certain heuristics.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `request` | `uint32_t` | Requested number of rows per strip; zero requests the library default. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFDefaultStripSize ( TIFF * tif , uint32_t request )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFDefaultStripSize`](../image.lm2#L80131):**

```lm2
image\tiff\libtiff\TIFFDefaultStripSize(input_tif input_request)
```

**C implementation:** [tif_strip.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-252)

Source: [tif_strip.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-246) · [tiffio.h:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-413) · [LMX adapter: image.lm2:80122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b1cf2f88c39b7d4e"></a>
## `TIFFDefaultTileSize`

Compute a default tile size based on the image characteristics and a requested value. If a request is <1 then we choose a size according to certain heuristics.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@uint32_t` | Input requested tile width and output adjusted/default tile width. † |
| `arg3` | `@uint32_t` | Input requested tile height and output adjusted/default tile height. † |

```c
extern void TIFFDefaultTileSize ( TIFF * , uint32_t * , uint32_t * )
```

**Native result:** `void`.

**Call shape [`TIFFDefaultTileSize`](../image.lm2#L79965):**

```lm2
image\tiff\libtiff\TIFFDefaultTileSize(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-260)

Source: [tif_tile.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-254) · [tiffio.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-414) · [LMX adapter: image.lm2:79956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79956) · [tif_tile.c:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3f451298305ee3fb"></a>
## `TIFFDeferStrileArrayWriting`

This is an advanced writing function that must be used in a particular sequence, and generally together with TIFFForceStrileArrayWriting(), to make its intended effect. Its aim is to modify the location where the [Strip/Tile][Offsets/ByteCounts] arrays are located in the file. More precisely, when TIFFWriteCheck() will be called, the tag entries for those arrays will be written with type = count = offset = 0 as a temporary value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFDeferStrileArrayWriting ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFDeferStrileArrayWriting`](../image.lm2#L80833):**

```lm2
image\tiff\libtiff\TIFFDeferStrileArrayWriting(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-268)

Source: [tif_dirwrite.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-243) · [tiffio.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-460) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dirwrite.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e592f8646a758913"></a>
## `TIFFError`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg2` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFError ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form `TIFFError`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-46)

Source: [tiffio.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-498) · [LMX description: knowledge_extra_libtiff.lmx:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-89) · [tif_error.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_44446e60d02774c0"></a>
## `TIFFErrorExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Client handle supplied to the extended diagnostic handler. † |
| `arg2` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg3` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFErrorExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFErrorExt`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

Source: [tiffio.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-500) · [LMX description: knowledge_extra_libtiff.lmx:90](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-90) · [tif_error.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_41497ac628389a63"></a>
## `TIFFErrorExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg3` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFErrorExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFErrorExtR`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

Source: [tiffio.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-513) · [LMX description: knowledge_extra_libtiff.lmx:91](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-91) · [tif_error.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b679ebb18f145e9c"></a>
## `TIFFFdOpen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Already-open file descriptor used for TIFF input and output. † |
| `arg2` | `const: @char` | File name retained for TIFF diagnostics. † |
| `arg3` | `const: @char` | File access mode and TIFF-specific opening options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFFdOpen ( int , const char * , const char * )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFFdOpen`](../image.lm2#L79530):**

```lm2
image\tiff\libtiff\TIFFFdOpen(input_arg1 input_arg2 input_arg3)
```

**C implementation — source variants:** [tif_unix.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-210) · [tif_win32.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-209)

Source: [tiffio.h:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-544) · [LMX adapter: image.lm2:79522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_409086e7d13acead"></a>
## `TIFFFdOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Already-open file descriptor used for TIFF input and output. † |
| `arg2` | `const: @char` | File name retained for TIFF diagnostics. † |
| `arg3` | `const: @char` | File access mode and TIFF-specific opening options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFFdOpenExt ( int , const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFFdOpenExt`](../image.lm2#L79545):**

```lm2
image\tiff\libtiff\TIFFFdOpenExt(input_arg1 input_arg2 input_arg3 input_opts)
```

**C implementation — source variants:** [tif_unix.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-215) · [tif_win32.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-214)

Source: [tiffio.h:545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-545) · [LMX adapter: image.lm2:79535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79535)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b670b232d17c9f4"></a>
## `TIFFFieldDataType`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `TIFFDataType`.

```c
extern TIFFDataType TIFFFieldDataType ( const TIFFField * )
```

**Native result:** `TIFFDataType`.

**Call shape [`TIFFFieldDataType`](../image.lm2#L81164):**

```lm2
image\tiff\libtiff\TIFFFieldDataType(input_arg1)
```

**C implementation:** [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

Source: [tiffio.h:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-357) · [LMX adapter: image.lm2:81159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81159) · [tif_dirinfo.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-959)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_23a61b4e5c0db6ca"></a>
## `TIFFFieldIsAnonymous`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldIsAnonymous ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldIsAnonymous`](../image.lm2#L81182):**

```lm2
image\tiff\libtiff\TIFFFieldIsAnonymous(input_arg1)
```

**C implementation:** [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

Source: [tiffio.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-367) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-967)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_913e1579e5066dd2"></a>
## `TIFFFieldName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `const: @char`.

```c
extern const char * TIFFFieldName ( const TIFFField * )
```

**Native result:** `const char *`.

**Call shape [`TIFFFieldName`](../image.lm2#L81173):**

```lm2
image\tiff\libtiff\TIFFFieldName(input_arg1)
```

**C implementation:** [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

Source: [tiffio.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-356) · [LMX adapter: image.lm2:81168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81168) · [tif_dirinfo.c:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-957)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8489bb758c25b9d5"></a>
## `TIFFFieldPassCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldPassCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldPassCount`](../image.lm2#L81187):**

```lm2
image\tiff\libtiff\TIFFFieldPassCount(input_arg1)
```

**C implementation:** [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

Source: [tiffio.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-358) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-961)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0c2100868675643c"></a>
## `TIFFFieldReadCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldReadCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldReadCount`](../image.lm2#L81192):**

```lm2
image\tiff\libtiff\TIFFFieldReadCount(input_arg1)
```

**C implementation:** [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

Source: [tiffio.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-359) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-963)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5230f1cf4da420d7"></a>
## `TIFFFieldSetGetCountSize`

Return size of count parameter of TIFFSetField() and TIFFGetField() and also if it is required: 0=none, 2=uint16_t, 4=uint32_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldSetGetCountSize ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldSetGetCountSize`](../image.lm2#L81199):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetCountSize(input_arg1)
```

**C implementation:** [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-815)

Source: [tif_dirinfo.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-811) · [tiffio.h:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-364) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-815)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e14f409ed493cebb"></a>
## `TIFFFieldSetGetSize`

Return internal storage size of TIFFSetGetFieldType in bytes. TIFFSetField() and TIFFGetField() have to provide the parameter accordingly. Replaces internal functions _TIFFDataSize() and _TIFFSetGetFieldSize() with now extern available function TIFFFieldSetGetSize().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldSetGetSize ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldSetGetSize`](../image.lm2#L81207):**

```lm2
image\tiff\libtiff\TIFFFieldSetGetSize(input_arg1)
```

**C implementation:** [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-731)

Source: [tif_dirinfo.c:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-725) · [tiffio.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-362) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-731)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a32cf226c4f86d2c"></a>
## `TIFFFieldTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFFieldTag ( const TIFFField * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFFieldTag`](../image.lm2#L81221):**

```lm2
image\tiff\libtiff\TIFFFieldTag(input_arg1)
```

**C implementation:** [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

Source: [tiffio.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-355) · [LMX adapter: image.lm2:81216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81216) · [tif_dirinfo.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-955)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2fc87dccb6479729"></a>
## `TIFFFieldWithName`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @char` | Registered TIFF field name to look up. † |

**LMX result type:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFieldWithName ( TIFF * , const char * )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFieldWithName`](../image.lm2#L79786):**

```lm2
image\tiff\libtiff\TIFFFieldWithName(input_arg1 input_arg2)
```

**C implementation:** [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

Source: [tiffio.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-353) · [LMX adapter: image.lm2:79779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79779) · [tif_dirinfo.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-944)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1945b6f1842bfd18"></a>
## `TIFFFieldWithTag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |

**LMX result type:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFieldWithTag ( TIFF * , uint32_t )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFieldWithTag`](../image.lm2#L80082):**

```lm2
image\tiff\libtiff\TIFFFieldWithTag(input_arg1 input_arg2)
```

**C implementation:** [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

Source: [tiffio.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-352) · [LMX adapter: image.lm2:80075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80075) · [tif_dirinfo.c:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-933)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_08a1474bca012659"></a>
## `TIFFFieldWriteCount`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @TIFFField` | Descriptor of a TIFF tag and its field representation. † |

**LMX result type:** `int`.

```c
extern int TIFFFieldWriteCount ( const TIFFField * )
```

**Native result:** `int`.

**Call shape [`TIFFFieldWriteCount`](../image.lm2#L81212):**

```lm2
image\tiff\libtiff\TIFFFieldWriteCount(input_arg1)
```

**C implementation:** [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

Source: [tiffio.h:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-360) · [LMX adapter: image.lm2:81177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81177) · [tif_dirinfo.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-965)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_90a5af98a126e695"></a>
## `TIFFFileName`

Return open file's name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `const: @char`.

```c
extern const char * TIFFFileName ( TIFF * )
```

**Native result:** `const char *`.

**Call shape [`TIFFFileName`](../image.lm2#L80795):**

```lm2
image\tiff\libtiff\TIFFFileName(input_arg1)
```

**C implementation:** [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-805)

Source: [tif_open.c:802](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-802) · [tiffio.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-496) · [LMX adapter: image.lm2:80789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80789) · [tif_open.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-805)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8529c80af56ed092"></a>
## `TIFFFileno`

Return open file's I/O descriptor.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFileno ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFFileno`](../image.lm2#L80839):**

```lm2
image\tiff\libtiff\TIFFFileno(input_arg1)
```

<a id="worked-capi_8529c80af56ed092"></a>
**LMX example · `TIFFFileno`**

A TIFF file was opened through file descriptor `original`. Check which descriptor is associated with `tiff`.

```lm2
int:
    descriptor := image\tiff\libtiff\TIFFFileno(tiff)
    sameFileDescriptor := descriptor = original
```

If the descriptor has not been changed since opening, the original number is returned and `sameFileDescriptor` equals 1.

**C implementation:** [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-820)

Source: [tif_open.c:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-817) · [tiffio.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-415) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-820)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_76e0c4e696c94d70"></a>
## `TIFFFindCODEC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |

**LMX result type:** `const: @TIFFCodec`.

```c
extern const TIFFCodec * TIFFFindCODEC ( uint16_t )
```

**Native result:** `const TIFFCodec *`.

**Call shape [`TIFFFindCODEC`](../image.lm2#L81336):**

```lm2
image\tiff\libtiff\TIFFFindCODEC(input_arg1)
```

**C implementation:** [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

Source: [tiffio.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-316) · [LMX adapter: image.lm2:81331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81331) · [tif_compress.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_bf185ab1a2612a30"></a>
## `TIFFFindField`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |
| `arg3` | `TIFFDataType` | Required TIFF field data type, or TIFF_ANY for any type. † |

**LMX result type:** `const: @TIFFField`.

```c
extern const TIFFField * TIFFFindField ( TIFF * , uint32_t , TIFFDataType )
```

**Native result:** `const TIFFField *`.

**Call shape [`TIFFFindField`](../image.lm2#L80187):**

```lm2
image\tiff\libtiff\TIFFFindField(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

Source: [tiffio.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-351) · [LMX adapter: image.lm2:80178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80178) · [tif_dirinfo.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-881)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f6195af5dbe83e48"></a>
## `TIFFFlush`

TIFF Library.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFlush ( TIFF * tif )
```

**Native result:** `int`.

**Call shape [`TIFFFlush`](../image.lm2#L81015):**

```lm2
image\tiff\libtiff\TIFFFlush(input_tif)
```

<a id="worked-capi_f6195af5dbe83e48"></a>
**LMX example · `TIFFFlush`**

Compare the result of `TIFFFlush` with a reference value `expected` of the same type.

```lm2
int: observed := image\tiff\libtiff\TIFFFlush(tif), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_flush.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-30)

Source: [tif_flush.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-25) · [tiffio.h:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-386) · [LMX adapter: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_559f8fa69fd607f2"></a>
## `TIFFFlushData`

Flush buffered data to the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFFlushData ( TIFF * tif )
```

**Native result:** `int`.

**Call shape [`TIFFFlushData`](../image.lm2#L81021):**

```lm2
image\tiff\libtiff\TIFFFlushData(input_tif)
```

<details>
<summary>Details from the library documentation</summary>

Frank Warmerdam'2000: I modified this to return 1 if TIFF_BEENWRITING
is not set, so that TIFFFlush() will proceed to write out the directory.
The documentation says returning 1 is an error indicator, but not having
been writing isn't exactly a an error.  Hopefully this doesn't cause
problems for other people.

</details>

**C implementation:** [tif_flush.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-146)

Source: [tif_flush.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-137) · [tiffio.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-387) · [LMX adapter: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b15fa1d0e83e876a"></a>
## `TIFFForceStrileArrayWriting`

This is an advanced writing function that must be used in a particular sequence, and together with TIFFDeferStrileArrayWriting(), to make its intended effect. Its aim is to force the writing of the [Strip/Tile][Offsets/ByteCounts] arrays at the end of the file, when they have not yet been rewritten.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFForceStrileArrayWriting ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFForceStrileArrayWriting`](../image.lm2#L80847):**

```lm2
image\tiff\libtiff\TIFFForceStrileArrayWriting(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-76)

Source: [tif_flush.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-57) · [tiffio.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-461) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_flush.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_flush.c&lang=en#line-76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8689ece2a64e6379"></a>
## `TIFFFreeDirectory`

Release storage associated with a directory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

```c
extern void TIFFFreeDirectory ( TIFF * )
```

**Native result:** `void`.

**Call shape [`TIFFFreeDirectory`](../image.lm2#L81005):**

```lm2
image\tiff\libtiff\TIFFFreeDirectory(input_arg1)
```

**C implementation:** [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1659)

Source: [tif_dir.c:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1656) · [tiffio.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-444) · [LMX adapter: image.lm2:81000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81000) · [tif_dir.c:1659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cf7b52b520f4da9"></a>
## `TIFFGetBitRevTable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `int` | Nonzero selects the bit-reversal lookup table; zero selects the identity table. † |

**LMX result type:** `const: @uchar`.

```c
extern const unsigned char * TIFFGetBitRevTable ( int )
```

**Native result:** `const unsigned char *`.

**Call shape [`TIFFGetBitRevTable`](../image.lm2#L79378):**

```lm2
image\tiff\libtiff\TIFFGetBitRevTable(input_arg1)
```

**C implementation:** [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

Source: [tiffio.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-603) · [LMX adapter: image.lm2:79373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79373) · [tif_swab.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2086fcb9db45882b"></a>
## `TIFFGetClientInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @char` | Name identifying a client-information entry on this TIFF handle. † |

**LMX result type:** `@`.

```c
extern void * TIFFGetClientInfo ( TIFF * , const char * )
```

**Native result:** `void *`.

**Call shape [`TIFFGetClientInfo`](../image.lm2#L79775):**

```lm2
image\tiff\libtiff\TIFFGetClientInfo(input_arg1 input_arg2)
```

**C implementation:** [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

Source: [tiffio.h:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-381) · [LMX adapter: image.lm2:79768](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79768) · [tif_extension.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-64)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_187370964aacabcd"></a>
## `TIFFGetCloseProc`

Return pointer to file close method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFCloseProc`.

```c
extern TIFFCloseProc TIFFGetCloseProc ( TIFF * )
```

**Native result:** `TIFFCloseProc`.

**Call shape [`TIFFGetCloseProc`](../image.lm2#L80729):**

```lm2
image\tiff\libtiff\TIFFGetCloseProc(input_arg1)
```

**C implementation:** [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-934)

Source: [tif_open.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-931) · [tiffio.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-430) · [LMX adapter: image.lm2:80723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80723) · [tif_open.c:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-934)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_581ba05e313b9013"></a>
## `TIFFGetConfiguredCODECs`

Get list of configured codecs, both built-in and registered by user. Caller is responsible to free this structure.

### Arguments

No arguments.

**LMX result type:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFGetConfiguredCODECs ( void )
```

**Result:** returns array of TIFFCodec records (the last record should be NULL)
or NULL if function failed.

**Call shape [`TIFFGetConfiguredCODECs`](../image.lm2#L80710):**

```lm2
image\tiff\libtiff\TIFFGetConfiguredCODECs()
```

**C implementation:** [tif_compress.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-285)

Source: [tif_compress.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-277) · [tiffio.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-320) · [LMX adapter: image.lm2:80702](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80702)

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

Source: [tiffio.h:388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-388) · [LMX description: knowledge_extra_libtiff.lmx:123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-123)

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

Source: [tiffio.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-390) · [LMX description: knowledge_extra_libtiff.lmx:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_137116ccc523adf8"></a>
## `TIFFGetMapFileProc`

Return pointer to memory mapping method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFMapFileProc`.

```c
extern TIFFMapFileProc TIFFGetMapFileProc ( TIFF * )
```

**Native result:** `TIFFMapFileProc`.

**Call shape [`TIFFGetMapFileProc`](../image.lm2#L80739):**

```lm2
image\tiff\libtiff\TIFFGetMapFileProc(input_arg1)
```

**C implementation:** [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-944)

Source: [tif_open.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-941) · [tiffio.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-432) · [LMX adapter: image.lm2:80733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80733) · [tif_open.c:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-944)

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

**Call shape [`TIFFGetMaxCompressionRatio`](../image.lm2#L81076):**

```lm2
image\tiff\libtiff\TIFFGetMaxCompressionRatio(input_tif)
```

**C implementation:** [tif_compress.c:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-195)

Source: [tiffio.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-587) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_2ddc4c296b2d696d"></a>
## `TIFFGetMode`

Return read/write mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFGetMode ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFGetMode`](../image.lm2#L80853):**

```lm2
image\tiff\libtiff\TIFFGetMode(input_arg1)
```

**C implementation:** [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-850)

Source: [tif_open.c:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-847) · [tiffio.h:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-419) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-850)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_cdc2701fa9b2720b"></a>
## `TIFFGetReadProc`

Return pointer to file read method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetReadProc ( TIFF * )
```

**Native result:** `TIFFReadWriteProc`.

**Call shape [`TIFFGetReadProc`](../image.lm2#L80749):**

```lm2
image\tiff\libtiff\TIFFGetReadProc(input_arg1)
```

**C implementation:** [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-919)

Source: [tif_open.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-916) · [tiffio.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-427) · [LMX adapter: image.lm2:80743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80743) · [tif_open.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-919)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c19e78d8cd579d7f"></a>
## `TIFFGetSeekProc`

Return pointer to file seek method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFSeekProc`.

```c
extern TIFFSeekProc TIFFGetSeekProc ( TIFF * )
```

**Native result:** `TIFFSeekProc`.

**Call shape [`TIFFGetSeekProc`](../image.lm2#L80765):**

```lm2
image\tiff\libtiff\TIFFGetSeekProc(input_arg1)
```

<a id="worked-capi_c19e78d8cd579d7f"></a>
**LMX example · `TIFFGetSeekProc`**

Collect the inputs of `TIFFGetSeekProc` in one method description.

```lm2
ReadTIFFGetSeekProc:
    @image\tiff\libtiff\TIFF: inputTIFF1
    return: image\tiff\libtiff\TIFFSeekProc
    run:
        return: image\tiff\libtiff\TIFFGetSeekProc(inputTIFF1)
```

Calling `run` yields a `TIFFSeekProc` value that another method of the same input type can receive.

**C implementation:** [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-929)

Source: [tif_open.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-926) · [tiffio.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-429) · [LMX adapter: image.lm2:80759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80759) · [tif_open.c:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-929)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_792bd1bd025a65c6"></a>
## `TIFFGetSizeProc`

Return pointer to file size requesting method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFSizeProc`.

```c
extern TIFFSizeProc TIFFGetSizeProc ( TIFF * )
```

**Native result:** `TIFFSizeProc`.

**Call shape [`TIFFGetSizeProc`](../image.lm2#L80775):**

```lm2
image\tiff\libtiff\TIFFGetSizeProc(input_arg1)
```

**C implementation:** [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-939)

Source: [tif_open.c:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-936) · [tiffio.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-431) · [LMX adapter: image.lm2:80769](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80769) · [tif_open.c:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_415a7315472816f7"></a>
## `TIFFGetStrileByteCount`

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileByteCount ( TIFF * tif , uint32_t strile )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileByteCount`](../image.lm2#L80143):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCount(input_tif input_strile)
```

<a id="worked-capi_415a7315472816f7"></a>
**LMX example · `TIFFGetStrileByteCount`**

Compare the result of `TIFFGetStrileByteCount` with a threshold of 16, including the boundary.

```lm2
uint64_t: measured := image\tiff\libtiff\TIFFGetStrileByteCount(tif strile)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tif_dirread.c:8524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8524)

Source: [tif_dirread.c:8522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8522) · [tiffio.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-606) · [LMX adapter: image.lm2:80135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4f686f54d79ca21"></a>
## `TIFFGetStrileByteCountWithErr`

Return the value of the TileByteCounts/StripByteCounts array for the specified tile/strile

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

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileByteCountWithErr`](../image.lm2#L80329):**

```lm2
image\tiff\libtiff\TIFFGetStrileByteCountWithErr(input_tif input_strile input_pbErr)
```

**C implementation:** [tif_dirread.c:8531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8531)

Source: [tif_dirread.c:8529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8529) · [tiffio.h:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-609) · [LMX adapter: image.lm2:80319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80319)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7875a8ce1a075a56"></a>
## `TIFFGetStrileOffset`

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strile` | `uint32_t` | Strip or tile index whose byte count or file offset is queried. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFGetStrileOffset ( TIFF * tif , uint32_t strile )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileOffset`](../image.lm2#L80150):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffset(input_tif input_strile)
```

<a id="worked-capi_7875a8ce1a075a56"></a>
**LMX example · `TIFFGetStrileOffset`**

Compare the result of `TIFFGetStrileOffset` with a reference value `expected` of the same type.

```lm2
uint64_t: observed := image\tiff\libtiff\TIFFGetStrileOffset(tif strile)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_dirread.c:8507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8507)

Source: [tif_dirread.c:8505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8505) · [tiffio.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-605) · [LMX adapter: image.lm2:80135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4d8378c3f655c3c"></a>
## `TIFFGetStrileOffsetWithErr`

Return the value of the TileOffsets/StripOffsets array for the specified tile/strile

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

**Native result:** `uint64_t`.

**Call shape [`TIFFGetStrileOffsetWithErr`](../image.lm2#L80337):**

```lm2
image\tiff\libtiff\TIFFGetStrileOffsetWithErr(input_tif input_strile input_pbErr)
```

**C implementation:** [tif_dirread.c:8514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8514)

Source: [tif_dirread.c:8512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-8512) · [tiffio.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-607) · [LMX adapter: image.lm2:80319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80319)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1b9d32b0a518e2f2"></a>
## `TIFFGetTagListCount`

* Stuff, related to tag handling and creating custom tags.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFGetTagListCount ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFGetTagListCount`](../image.lm2#L80859):**

```lm2
image\tiff\libtiff\TIFFGetTagListCount(input_arg1)
```

<a id="worked-capi_1b9d32b0a518e2f2"></a>
**LMX example · `TIFFGetTagListCount`**

Compare the result of `TIFFGetTagListCount` with a threshold of 16, including the boundary.

```lm2
int:
    measured := image\tiff\libtiff\TIFFGetTagListCount(inputTIFF1)
    atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

TIFF Library.

Various routines support external extension of the tag set, and other
application extension capabilities.

</details>

**C implementation:** [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-34)

Source: [tif_extension.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-25) · [tiffio.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-335) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tiffio.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-338) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_extension.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-34)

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

**Call shape [`TIFFGetTagListEntry`](../image.lm2#L79817):**

```lm2
image\tiff\libtiff\TIFFGetTagListEntry(input_arg1 input_tag_index)
```

**C implementation:** [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

Source: [tiffio.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-339) · [LMX adapter: image.lm2:79810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79810) · [tif_extension.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9b37096c068f4b2"></a>
## `TIFFGetUnmapFileProc`

Return pointer to memory unmapping method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFUnmapFileProc`.

```c
extern TIFFUnmapFileProc TIFFGetUnmapFileProc ( TIFF * )
```

**Native result:** `TIFFUnmapFileProc`.

**Call shape [`TIFFGetUnmapFileProc`](../image.lm2#L80785):**

```lm2
image\tiff\libtiff\TIFFGetUnmapFileProc(input_arg1)
```

**C implementation:** [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-949)

Source: [tif_open.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-946) · [tiffio.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-433) · [LMX adapter: image.lm2:80779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80779) · [tif_open.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-949)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e431c40c18f4fcd4"></a>
## `TIFFGetVersion`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
extern const char * TIFFGetVersion ( void )
```

**Native result:** `const char *`.

**Call shape [`TIFFGetVersion`](../image.lm2#L80699):**

```lm2
image\tiff\libtiff\TIFFGetVersion()
```

<a id="worked-capi_e431c40c18f4fcd4"></a>
**LMX example · `TIFFGetVersion`**

Save the address returned by `TIFFGetVersion` and check it before accessing the data.

```lm2
const: @char: address := image\tiff\libtiff\TIFFGetVersion()
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [tif_version.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_version.c&lang=en#line-28)

Source: [tiffio.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-314) · [LMX adapter: image.lm2:80694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80694)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d7db1f3e93a3fddb"></a>
## `TIFFGetWriteProc`

Return pointer to file write method.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `TIFFReadWriteProc`.

```c
extern TIFFReadWriteProc TIFFGetWriteProc ( TIFF * )
```

**Native result:** `TIFFReadWriteProc`.

**Call shape [`TIFFGetWriteProc`](../image.lm2#L80755):**

```lm2
image\tiff\libtiff\TIFFGetWriteProc(input_arg1)
```

<a id="worked-capi_d7db1f3e93a3fddb"></a>
**LMX example · `TIFFGetWriteProc`**

Collect the inputs of `TIFFGetWriteProc` in one method description.

```lm2
ReadTIFFGetWriteProc:
    @image\tiff\libtiff\TIFF: inputTIFF1
    return: image\tiff\libtiff\TIFFReadWriteProc
    run:
        return: image\tiff\libtiff\TIFFGetWriteProc(inputTIFF1)
```

Calling `run` yields a `TIFFReadWriteProc` value that another method of the same input type can receive.

**C implementation:** [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-924)

Source: [tif_open.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-921) · [tiffio.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-428) · [LMX adapter: image.lm2:80743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80743) · [tif_open.c:924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-924)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_afdb2f613c7e81d6"></a>
## `TIFFIsBigEndian`

Return nonzero if given file was written in big-endian order.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsBigEndian ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsBigEndian`](../image.lm2#L80865):**

```lm2
image\tiff\libtiff\TIFFIsBigEndian(input_arg1)
```

**C implementation:** [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-906)

Source: [tif_open.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-903) · [tiffio.h:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-425) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-906)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_155e1eadb483a51f"></a>
## `TIFFIsBigTIFF`

Return nonzero if given file is BigTIFF style.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsBigTIFF ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsBigTIFF`](../image.lm2#L80871):**

```lm2
image\tiff\libtiff\TIFFIsBigTIFF(input_arg1)
```

**C implementation:** [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-914)

Source: [tif_open.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-911) · [tiffio.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-426) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c64e1b49f4c3aff0"></a>
## `TIFFIsByteSwapped`

Return nonzero if the file has byte-swapped data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsByteSwapped ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsByteSwapped`](../image.lm2#L80877):**

```lm2
image\tiff\libtiff\TIFFIsByteSwapped(input_arg1)
```

**C implementation:** [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-891)

Source: [tif_open.c:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-888) · [tiffio.h:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-422) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-891)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f0701bb764382ae6"></a>
## `TIFFIsCODECConfigured`

Check whether we have working codec for the specific coding scheme.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |

**LMX result type:** `int`.

```c
extern int TIFFIsCODECConfigured ( uint16_t )
```

**Result:** returns 1 if the codec is configured and working. Otherwise
0 will be returned.

**Call shape [`TIFFIsCODECConfigured`](../image.lm2#L81327):**

```lm2
image\tiff\libtiff\TIFFIsCODECConfigured(input_arg1)
```

**C implementation:** [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-146)

Source: [tif_codec.c:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-139) · [tiffio.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-319) · [LMX adapter: image.lm2:81320](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81320) · [tif_codec.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_codec.c&lang=en#line-146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c92fe91053e52bbf"></a>
## `TIFFIsMSB2LSB`

Return nonzero if the data is returned in MSB-to-LSB bit order.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsMSB2LSB ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsMSB2LSB`](../image.lm2#L80883):**

```lm2
image\tiff\libtiff\TIFFIsMSB2LSB(input_arg1)
```

**C implementation:** [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-901)

Source: [tif_open.c:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-898) · [tiffio.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-424) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_79772dcd77b41f63"></a>
## `TIFFIsTiled`

Return nonzero if file is organized in tiles; zero if organized as strips.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsTiled ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsTiled`](../image.lm2#L80889):**

```lm2
image\tiff\libtiff\TIFFIsTiled(input_arg1)
```

<a id="worked-capi_79772dcd77b41f63"></a>
**LMX example · `TIFFIsTiled`**

Record the answer from `TIFFIsTiled` and count true results.

```lm2
int: matches := 0, flag := image\tiff\libtiff\TIFFIsTiled(inputTIFF1)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-866)

Source: [tif_open.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-862) · [tiffio.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-421) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-866)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_acbd6252251b79e4"></a>
## `TIFFIsUpSampled`

Return nonzero if the data is returned up-sampled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFIsUpSampled ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFIsUpSampled`](../image.lm2#L80895):**

```lm2
image\tiff\libtiff\TIFFIsUpSampled(input_arg1)
```

**C implementation:** [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-896)

Source: [tif_open.c:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-893) · [tiffio.h:423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-423) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_open.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-896)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_86ece1600e0f5b9e"></a>
## `TIFFLastDirectory`

Return an indication of whether or not we are at the last directory in the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFLastDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFLastDirectory`](../image.lm2#L80901):**

```lm2
image\tiff\libtiff\TIFFLastDirectory(input_arg1)
```

**C implementation:** [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2266)

Source: [tif_dir.c:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2262) · [tiffio.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-449) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dir.c:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2266)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ecc289faeb7dc23e"></a>
## `TIFFMergeFieldInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @[]TIFFFieldInfo` | Array of additional TIFF field definitions to register. † |
| `arg3` | `uint32_t` | Number of field definitions in info. † |

**LMX result type:** `int`.

```c
extern int TIFFMergeFieldInfo ( TIFF * , const TIFFFieldInfo [ ] , uint32_t )
```

**Native result:** `int`.

**Call shape [`TIFFMergeFieldInfo`](../image.lm2#L79751):**

```lm2
image\tiff\libtiff\TIFFMergeFieldInfo(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

Source: [tiffio.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-666) · [LMX adapter: image.lm2:79742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79742) · [tif_dirinfo.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirinfo.c&lang=en#line-1244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3255f8fc70ac1b8"></a>
## `TIFFNumberOfDirectories`

Count the number of directories in a file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `tdir_t`.

```c
extern tdir_t TIFFNumberOfDirectories ( TIFF * )
```

**Native result:** `tdir_t`.

**Call shape [`TIFFNumberOfDirectories`](../image.lm2#L80948):**

```lm2
image\tiff\libtiff\TIFFNumberOfDirectories(input_arg1)
```

**C implementation:** [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2069)

Source: [tif_dir.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2066) · [tiffio.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-436) · [LMX adapter: image.lm2:80936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80936) · [tif_dir.c:2069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2069)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_d4b9df1ecb67ba36"></a>
## `TIFFNumberOfStrips`

Compute how many strips are in an image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfStrips ( TIFF * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFNumberOfStrips`](../image.lm2#L80980):**

```lm2
image\tiff\libtiff\TIFFNumberOfStrips(input_arg1)
```

**C implementation:** [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-76)

Source: [tif_strip.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-73) · [tiffio.h:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-567) · [LMX adapter: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962) · [tif_strip.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-76)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fe0f060a176adfa4"></a>
## `TIFFNumberOfTiles`

Compute how many tiles are in an image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint32_t`.

```c
extern uint32_t TIFFNumberOfTiles ( TIFF * )
```

**Native result:** `uint32_t`.

**Call shape [`TIFFNumberOfTiles`](../image.lm2#L80986):**

```lm2
image\tiff\libtiff\TIFFNumberOfTiles(input_arg1)
```

**C implementation:** [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-146)

Source: [tif_tile.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-143) · [tiffio.h:561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-561) · [LMX adapter: image.lm2:80962](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80962) · [tif_tile.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-146)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_14f3b07949f990f4"></a>
## `TIFFOpen`

Open a TIFF file for read/writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpen ( const char * , const char * )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpen`](../image.lm2#L79368):**

```lm2
image\tiff\libtiff\TIFFOpen(input_arg1 input_arg2)
```

**C implementation — source variants:** [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-233) · [tif_win32.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-246)

Source: [tif_unix.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-230) · [tiffio.h:537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-537) · [LMX adapter: image.lm2:79361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79361) · [tif_unix.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e1a1dc5ee55ded25"></a>
## `TIFFOpenExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenExt ( const char * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenExt`](../image.lm2#L79405):**

```lm2
image\tiff\libtiff\TIFFOpenExt(input_arg1 input_arg2 input_opts)
```

**C implementation — source variants:** [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238) · [tif_win32.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-251)

Source: [tiffio.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-538) · [LMX adapter: image.lm2:79397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79397) · [tif_unix.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-238)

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

**Call shape [`TIFFOpenOptionsAlloc`](../image.lm2#L80718):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsAlloc()
```

**C implementation:** [tif_open.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-80)

Source: [tiffio.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-517) · [LMX adapter: image.lm2:80713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80713)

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

**Call shape [`TIFFOpenOptionsFree`](../image.lm2#L81145):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsFree(input_arg1)
```

**C implementation:** [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

Source: [tiffio.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-518) · [LMX adapter: image.lm2:81141](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81141) · [tif_open.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-87)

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

**Call shape [`TIFFOpenOptionsSetErrorHandlerExtR`](../image.lm2#L79610):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetErrorHandlerExtR(input_opts input_handler input_errorhandler_user_data)
```

**C implementation:** [tif_open.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-121)

Source: [tiffio.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-529) · [LMX adapter: image.lm2:79602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79602)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_50f31fb7d12463c3"></a>
## `TIFFOpenOptionsSetMaxCumulatedMemAlloc`

Define a limit in bytes for the cumulated memory allocations done by libtiff on a given TIFF handle. If max_cumulated_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxSingleMemAlloc() will be applied.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `max_cumulated_mem_alloc` | `tmsize_t` | Maximum cumulative allocation size in bytes allowed for the TIFF handle. † |

```c
extern void TIFFOpenOptionsSetMaxCumulatedMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_cumulated_mem_alloc )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetMaxCumulatedMemAlloc`](../image.lm2#L79648):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxCumulatedMemAlloc(input_opts input_max_cumulated_mem_alloc)
```

**C implementation:** [tif_open.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-106)

Source: [tif_open.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-100) · [tiffio.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-523) · [LMX adapter: image.lm2:79639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79639)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_70f4c4f33f29ecea"></a>
## `TIFFOpenOptionsSetMaxSingleMemAlloc`

Define a limit in bytes for a single memory allocation done by libtiff. If max_single_mem_alloc is set to 0, which is the default, no other limit that the underlying _TIFFmalloc() or TIFFOpenOptionsSetMaxCumulatedMemAlloc() will be applied.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `max_single_mem_alloc` | `tmsize_t` | Maximum permitted size in bytes of one allocation made through the TIFF handle. † |

```c
extern void TIFFOpenOptionsSetMaxSingleMemAlloc ( TIFFOpenOptions * opts , tmsize_t max_single_mem_alloc )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetMaxSingleMemAlloc`](../image.lm2#L79662):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetMaxSingleMemAlloc(input_opts input_max_single_mem_alloc)
```

**C implementation:** [tif_open.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-94)

Source: [tif_open.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-89) · [tiffio.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-520) · [LMX adapter: image.lm2:79652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79652)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a6bef27d58dc8fcf"></a>
## `TIFFOpenOptionsSetWarnAboutUnknownTags`

Whether a warning should be emitted when encountering a unknown tag. Default is FALSE since libtiff 4.7.1

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |
| `warn_about_unknown_tags` | `int` | Whether unknown TIFF tags produce warnings. † |

```c
extern void TIFFOpenOptionsSetWarnAboutUnknownTags ( TIFFOpenOptions * opts , int warn_about_unknown_tags )
```

**Native result:** `void`.

**Call shape [`TIFFOpenOptionsSetWarnAboutUnknownTags`](../image.lm2#L79634):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarnAboutUnknownTags(input_opts input_warn_about_unknown_tags)
```

**C implementation:** [tif_open.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-115)

Source: [tif_open.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-112) · [tiffio.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-526) · [LMX adapter: image.lm2:79627](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79627)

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

**Call shape [`TIFFOpenOptionsSetWarningHandlerExtR`](../image.lm2#L79622):**

```lm2
image\tiff\libtiff\TIFFOpenOptionsSetWarningHandlerExtR(input_opts input_handler input_warnhandler_user_data)
```

**C implementation:** [tif_open.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-129)

Source: [tiffio.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-533) · [LMX adapter: image.lm2:79614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0995f39b4a2e6f7d"></a>
## `TIFFOpenW`

Open a TIFF file with a Unicode filename, for read/writing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @wchar_t` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenW ( const wchar_t * , const char * )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenW`](../image.lm2#L79472):**

```lm2
image\tiff\libtiff\TIFFOpenW(input_arg1 input_arg2)
```

**C implementation — source variants:** [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-279) · [tif_win32.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-302)

Source: [tif_unix.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-276) · [tiffio.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-540) · [LMX adapter: image.lm2:79464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79464) · [tif_unix.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_7c022437737fc613"></a>
## `TIFFOpenWExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @wchar_t` | Name of the TIFF file or client stream, also used in diagnostics. † |
| `arg2` | `const: @char` | File opening mode and TIFF-specific mode options. † |
| `opts` | `@TIFFOpenOptions` | Options used when opening a TIFF image file. † |

**LMX result type:** `@TIFF`.

```c
extern TIFF * TIFFOpenWExt ( const wchar_t * , const char * , TIFFOpenOptions * opts )
```

**Native result:** `TIFF *`.

**Call shape [`TIFFOpenWExt`](../image.lm2#L79486):**

```lm2
image\tiff\libtiff\TIFFOpenWExt(input_arg1 input_arg2 input_opts)
```

**C implementation — source variants:** [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283) · [tif_win32.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_win32.c&lang=en#line-307)

Source: [tiffio.h:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-541) · [LMX adapter: image.lm2:79477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79477) · [tif_unix.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_unix.c&lang=en#line-283)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f9e78e8d853eec90"></a>
## `TIFFPrintDirectory`

Print the contents of the current directory to the specified stdio file stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@FILE` | C file stream used by the operation. † |
| `arg3` | `long` | Flags selecting extra directory details to print. † |

```c
extern void TIFFPrintDirectory ( TIFF * , FILE * , long )
```

**Native result:** `void`.

**Call shape [`TIFFPrintDirectory`](../image.lm2#L79847):**

```lm2
image\tiff\libtiff\TIFFPrintDirectory(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-248)

Source: [tif_print.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-244) · [tiffio.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-474) · [LMX adapter: image.lm2:79838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79838) · [tif_print.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_print.c&lang=en#line-248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_42836e305fd73d7b"></a>
## `TIFFRGBAImageBegin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFFRGBAImage` | RGBA conversion state initialized from the TIFF image. † |
| `arg2` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg3` | `int` | Whether decoding stops when an error is encountered. † |
| `arg4` | `@[]char` | Caller-supplied 1024-character buffer receiving a diagnostic on failure. † |

**LMX result type:** `int`.

```c
extern int TIFFRGBAImageBegin ( TIFFRGBAImage * , TIFF * , int , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape [`TIFFRGBAImageBegin`](../image.lm2#L79678):**

```lm2
image\tiff\libtiff\TIFFRGBAImageBegin(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

Source: [tiffio.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-491) · [LMX adapter: image.lm2:79667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79667) · [tif_getimage.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-311)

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

**Call shape [`TIFFRGBAImageEnd`](../image.lm2#L81154):**

```lm2
image\tiff\libtiff\TIFFRGBAImageEnd(input_arg1)
```

**C implementation:** [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

Source: [tiffio.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-494) · [LMX adapter: image.lm2:81150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81150) · [tif_getimage.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-254)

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

**Call shape [`TIFFRGBAImageGet`](../image.lm2#L79693):**

```lm2
image\tiff\libtiff\TIFFRGBAImageGet(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

Source: [tiffio.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-492) · [LMX adapter: image.lm2:79683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79683) · [tif_getimage.c:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-590)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c3b86d9dcf1f64f7"></a>
## `TIFFRGBAImageOK`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@[]char` | Caller-supplied 1024-character buffer receiving a diagnostic on failure. † |

**LMX result type:** `int`.

```c
extern int TIFFRGBAImageOK ( TIFF * , char [ 1024 ] )
```

**Native result:** `int`.

**Call shape [`TIFFRGBAImageOK`](../image.lm2#L79737):**

```lm2
image\tiff\libtiff\TIFFRGBAImageOK(input_arg1 input_arg2)
```

**C implementation:** [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

Source: [tiffio.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-490) · [LMX adapter: image.lm2:79730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79730) · [tif_getimage.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-84)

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

**Call shape [`TIFFRasterScanlineSize`](../image.lm2#L81037):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize(input_tif)
```

<a id="worked-capi_3d3392e9d73b2725"></a>
**LMX example · `TIFFRasterScanlineSize`**

Collect the inputs of `TIFFRasterScanlineSize` in one method description.

```lm2
ReadTIFFRasterScanlineSize:
    @image\tiff\libtiff\TIFF: tif
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFRasterScanlineSize(tif)
```

Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

**C implementation:** [tif_strip.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-409)

Source: [tiffio.h:400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-400) · [LMX adapter: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_11dfc8b0ba97efd3"></a>
## `TIFFRasterScanlineSize64`

Return the number of bytes required to store a complete decoded and packed raster scanline (as opposed to the I/O size returned by TIFFScanlineSize which may be less if data is store as separate planes).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFRasterScanlineSize64 ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFRasterScanlineSize64`](../image.lm2#L81083):**

```lm2
image\tiff\libtiff\TIFFRasterScanlineSize64(input_tif)
```

**C implementation:** [tif_strip.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-391)

Source: [tif_strip.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-385) · [tiffio.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-399) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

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

**Call shape [`TIFFRawStripSize`](../image.lm2#L80161):**

```lm2
image\tiff\libtiff\TIFFRawStripSize(input_tif input_strip)
```

**C implementation:** [tif_strip.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-202)

Source: [tiffio.h:404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-404) · [LMX adapter: image.lm2:80154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_953253e1220d3ca5"></a>
## `TIFFRawStripSize64`

Compute the # bytes in a raw strip.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `strip` | `uint32_t` | Strip index identifying the strip to access. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFRawStripSize64 ( TIFF * tif , uint32_t strip )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFRawStripSize64`](../image.lm2#L80173):**

```lm2
image\tiff\libtiff\TIFFRawStripSize64(input_tif input_strip)
```

**C implementation:** [tif_strip.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-187)

Source: [tif_strip.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-184) · [tiffio.h:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-403) · [LMX adapter: image.lm2:80165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b4ffc73dad62de61"></a>
## `TIFFReadBufferSetup`

Setup the raw data buffer in preparation for reading a strip of raw data. If the buffer is specified as zero, then a buffer of appropriate size is allocated by the library. Otherwise, the client must guarantee that the buffer is large enough to hold any individual strip of raw data.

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

**Native result:** `int`.

**Call shape [`TIFFReadBufferSetup`](../image.lm2#L79877):**

```lm2
image\tiff\libtiff\TIFFReadBufferSetup(input_tif input_bp input_size)
```

**C implementation:** [tif_read.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1486)

Source: [tif_read.c:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1477) · [tiffio.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-440) · [LMX adapter: image.lm2:79865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79865)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4cde705b661748e6"></a>
## `TIFFReadCustomDirectory`

Read custom directory from the arbitrary offset. The code is very similar to TIFFReadDirectory().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |
| `infoarray` | `const: @TIFFFieldArray` | Field-definition array describing the custom TIFF directory. † |

**LMX result type:** `int`.

```c
extern int TIFFReadCustomDirectory ( TIFF * tif , toff_t diroff , const TIFFFieldArray * infoarray )
```

**Native result:** `int`.

**Call shape [`TIFFReadCustomDirectory`](../image.lm2#L80058):**

```lm2
image\tiff\libtiff\TIFFReadCustomDirectory(input_tif input_diroff input_infoarray)
```

**C implementation:** [tif_dirread.c:5374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5374)

Source: [tif_dirread.c:5370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5370) · [tiffio.h:393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-393) · [LMX adapter: image.lm2:80048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80048)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e9f0444ab9f7c29e"></a>
## `TIFFReadDirectory`

Read the next TIFF directory from a file and convert it to the internal format. We read directories sequentially.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFReadDirectory ( TIFF * tif )
```

**Native result:** `int`.

**Call shape [`TIFFReadDirectory`](../image.lm2#L81028):**

```lm2
image\tiff\libtiff\TIFFReadDirectory(input_tif)
```

<a id="worked-capi_e9f0444ab9f7c29e"></a>
**LMX example · `TIFFReadDirectory`**

Compare the result of `TIFFReadDirectory` with a reference value `expected` of the same type.

```lm2
int: observed := image\tiff\libtiff\TIFFReadDirectory(tif), matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_dirread.c:4328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4328)

Source: [tif_dirread.c:4324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-4324) · [tiffio.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-392) · [LMX adapter: image.lm2:81009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ec3b982d4dd93cb4"></a>
## `TIFFReadEXIFDirectory`

EXIF is important special case of custom IFD, so we have a special function to read it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFReadEXIFDirectory ( TIFF * tif , toff_t diroff )
```

**Native result:** `int`.

**Call shape [`TIFFReadEXIFDirectory`](../image.lm2#L80024):**

```lm2
image\tiff\libtiff\TIFFReadEXIFDirectory(input_tif input_diroff)
```

**C implementation:** [tif_dirread.c:5560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5560)

Source: [tif_dirread.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5556) · [tiffio.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-395) · [LMX adapter: image.lm2:80016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4ca06bd01fc79f91"></a>
## `TIFFReadEncodedStrip`

Read a strip of data and decompress the specified amount into the user-supplied buffer.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadEncodedStrip`](../image.lm2#L80204):**

```lm2
image\tiff\libtiff\TIFFReadEncodedStrip(input_tif input_strip input_buf input_size)
```

**C implementation:** [tif_read.c:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-570)

Source: [tif_read.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-566) · [tiffio.h:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-568) · [LMX adapter: image.lm2:80192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_319fbd1a381ed05a"></a>
## `TIFFReadEncodedTile`

Read a tile of data and decompress the specified amount into the user-supplied buffer.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadEncodedTile`](../image.lm2#L80254):**

```lm2
image\tiff\libtiff\TIFFReadEncodedTile(input_tif input_tile input_buf input_size)
```

**C implementation:** [tif_read.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1039)

Source: [tif_read.c:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1035) · [tiffio.h:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-572) · [LMX adapter: image.lm2:80242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80242)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0aa823f358536136"></a>
## `TIFFReadFromUserBuffer`

Use the provided input buffer (inbuf, insize) and decompress it into (outbuf, outsize). This function replaces the use of TIFFReadEncodedStrip()/TIFFReadEncodedTile() when the user can provide the buffer for the input data, for example when he wants to avoid libtiff to read the strile offset/count values from the [Strip|Tile][Offsets/ByteCounts] array. inbuf content must be writable (if bit reversal is needed) Returns 1 in case of success, 0 otherwise.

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

**Native result:** `int`.

**Call shape [`TIFFReadFromUserBuffer`](../image.lm2#L80314):**

```lm2
image\tiff\libtiff\TIFFReadFromUserBuffer(input_tif input_strile input_inbuf input_insize input_outbuf input_outsize)
```

**C implementation:** [tif_read.c:1661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1661)

Source: [tif_read.c:1652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1652) · [tiffio.h:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-576) · [LMX adapter: image.lm2:80296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f3a1383a41b42dc3"></a>
## `TIFFReadGPSDirectory`

--: EXIF-GPS custom directory reading as another special case of custom IFD.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `diroff` | `toff_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFReadGPSDirectory ( TIFF * tif , toff_t diroff )
```

**Native result:** `int`.

**Call shape [`TIFFReadGPSDirectory`](../image.lm2#L80031):**

```lm2
image\tiff\libtiff\TIFFReadGPSDirectory(input_tif input_diroff)
```

**C implementation:** [tif_dirread.c:5568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5568)

Source: [tif_dirread.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirread.c&lang=en#line-5565) · [tiffio.h:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-396) · [LMX adapter: image.lm2:80016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80016)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ba6873cef6396084"></a>
## `TIFFReadRGBAImage`

Read the specified image into an ABGR-format raster. Use bottom left origin for raster by default.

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

**Native result:** `int`.

**Call shape [`TIFFReadRGBAImage`](../image.lm2#L80420):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImage(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**C implementation:** [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-659)

Source: [tif_getimage.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-655) · [tiffio.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-479) · [LMX adapter: image.lm2:80407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80407) · [tif_getimage.c:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-659)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_863e3bba3696bc69"></a>
## `TIFFReadRGBAImageOriented`

Read the specified image into an ABGR-format rastertaking in account specified orientation.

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

**Native result:** `int`.

**Call shape [`TIFFReadRGBAImageOriented`](../image.lm2#L80455):**

```lm2
image\tiff\libtiff\TIFFReadRGBAImageOriented(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**C implementation:** [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-634)

Source: [tif_getimage.c:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-630) · [tiffio.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-480) · [LMX adapter: image.lm2:80441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80441) · [tif_getimage.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-634)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_4c9231f42126911b"></a>
## `TIFFReadRGBAStrip`

Read a whole strip off data from the file, and convert to RGBA form. If this is the last strip, then it will only contain the portion of the strip that is actually within the image space. The result is organized in bottom to top form.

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

**Native result:** `int`.

**Call shape [`TIFFReadRGBAStrip`](../image.lm2#L80354):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStrip(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_4c9231f42126911b"></a>
**LMX example · `TIFFReadRGBAStrip`**

Compare the result of `TIFFReadRGBAStrip` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\tiff\libtiff\TIFFReadRGBAStrip(inputTIFF1 inputUint32T2 inputUint32T3)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3426)

Source: [tif_getimage.c:3419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3419) · [tiffio.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-484) · [LMX adapter: image.lm2:80342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80342) · [tif_getimage.c:3426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3426)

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

**Call shape [`TIFFReadRGBAStripExt`](../image.lm2#L80370):**

```lm2
image\tiff\libtiff\TIFFReadRGBAStripExt(input_arg1 input_arg2 input_arg3 input_stop_on_error)
```

**C implementation:** [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

Source: [tiffio.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-486) · [LMX adapter: image.lm2:80359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80359) · [tif_getimage.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ff4e3f3b2ecfd4ce"></a>
## `TIFFReadRGBATile`

Read a whole tile off data from the file, and convert to RGBA form. The returned RGBA data is organized from bottom to top of tile, and may include zeroed areas if the tile extends off the image.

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

**Native result:** `int`.

**Call shape [`TIFFReadRGBATile`](../image.lm2#L80402):**

```lm2
image\tiff\libtiff\TIFFReadRGBATile(input_arg1 input_arg2 input_arg3 input_arg4)
```

**C implementation:** [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3501)

Source: [tif_getimage.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3495) · [tiffio.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-485) · [LMX adapter: image.lm2:80390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80390) · [tif_getimage.c:3501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3501)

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

**Call shape [`TIFFReadRGBATileExt`](../image.lm2#L80436):**

```lm2
image\tiff\libtiff\TIFFReadRGBATileExt(input_arg1 input_arg2 input_arg3 input_arg4 input_stop_on_error)
```

**C implementation:** [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

Source: [tiffio.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-488) · [LMX adapter: image.lm2:80424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80424) · [tif_getimage.c:3507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_getimage.c&lang=en#line-3507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0a2a4603f90c33ba"></a>
## `TIFFReadRawStrip`

Read a strip of data from the file.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadRawStrip`](../image.lm2#L80213):**

```lm2
image\tiff\libtiff\TIFFReadRawStrip(input_tif input_strip input_buf input_size)
```

<a id="worked-capi_0a2a4603f90c33ba"></a>
**LMX example · `TIFFReadRawStrip`**

Collect the inputs of `TIFFReadRawStrip` in one method description.

```lm2
ReadTIFFReadRawStrip:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: strip
    @: buf
    image\tiff\libtiff\tmsize_t: size
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFReadRawStrip(tif strip buf size)
```

Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

**C implementation:** [tif_read.c:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-775)

Source: [tif_read.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-772) · [tiffio.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-570) · [LMX adapter: image.lm2:80192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f27dedd1d73e13c9"></a>
## `TIFFReadRawTile`

Read a tile of data from the file.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadRawTile`](../image.lm2#L80263):**

```lm2
image\tiff\libtiff\TIFFReadRawTile(input_tif input_tile input_buf input_size)
```

**C implementation:** [tif_read.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1260)

Source: [tif_read.c:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1257) · [tiffio.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-574) · [LMX adapter: image.lm2:80242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80242)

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

**Call shape [`TIFFReadScanline`](../image.lm2#L79901):**

```lm2
image\tiff\libtiff\TIFFReadScanline(input_tif input_buf input_row input_sample)
```

**C implementation:** [tif_read.c:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-489)

Source: [tiffio.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-475) · [LMX adapter: image.lm2:79890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79890)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)

<a id="scenario-more_data_tiff_scanline"></a>
**Read a TIFF scanline**

Write a minimal embedded TIFF containing two grayscale samples and read its scanline. Ask the decoder for scanline size before reading into a fixed buffer.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_data_tiff_scanline.lm3"

TiffScanline:
    return: int
    run:
        @Standard\File: file := Standard\fopen("pixels.tif", "wb")
        Standard\assert(file != 0 && Standard\fwrite(@TiffScanlineFixture\bytes[0], 1, 124, file) = 124)
        Standard\assert(Standard\fclose(file) = 0)
        @image\tiff\libtiff\TIFF: tiffImage := image\tiff\TIFFOpen("pixels.tif", "r")
        [2]uint8_t: pixels
        Standard\assert(tiffImage != 0 && image\tiff\TIFFScanlineSize(tiffImage) = 2)
        Standard\assert(image\tiff\TIFFReadScanline(tiffImage, @pixels[0], 0, 0) = 1)
        Standard\assert(pixels[0] = 0 && pixels[1] = 255)
        image\tiff\TIFFClose(tiffImage)
        Standard\assert(Standard\remove("pixels.tif") = 0)
        Standard\puts("TIFF grayscale row: 0, 255")
        return: 0
```

Verify a two-byte row containing black 0 and white 255. Close the image and remove the temporary file.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_tiff_scanline.lm3&lang=en&ref=main#line-1)


<a id="method-capi_84e6ffeda825c37a"></a>
## `TIFFReadTile`

Read and decompress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFReadTile`](../image.lm2#L79928):**

```lm2
image\tiff\libtiff\TIFFReadTile(input_tif input_buf input_x input_y input_z input_s)
```

**C implementation:** [tif_read.c:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1026)

Source: [tif_read.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_read.c&lang=en#line-1022) · [tiffio.h:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-562) · [LMX adapter: image.lm2:79914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_0835b957c51240b4"></a>
## `TIFFRegisterCODEC`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `uint16_t` | TIFF compression-scheme identifier. † |
| `arg2` | `const: @char` | Human-readable name registered for the compression codec. † |
| `arg3` | `TIFFInitMethod` | Codec initialization callback. † |

**LMX result type:** `@TIFFCodec`.

```c
extern TIFFCodec * TIFFRegisterCODEC ( uint16_t , const char * , TIFFInitMethod )
```

**Native result:** `TIFFCodec *`.

**Call shape [`TIFFRegisterCODEC`](../image.lm2#L80673):**

```lm2
image\tiff\libtiff\TIFFRegisterCODEC(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

Source: [tiffio.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-317) · [LMX adapter: image.lm2:80664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80664) · [tif_compress.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-228)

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

**Call shape [`TIFFReverseBits`](../image.lm2#L80649):**

```lm2
image\tiff\libtiff\TIFFReverseBits(input_cp input_n)
```

**C implementation:** [tif_swab.c:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-310)

Source: [tiffio.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-602) · [LMX adapter: image.lm2:80643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80643)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5f569faf90aca047"></a>
## `TIFFRewriteDirectory`

Similar to TIFFWriteDirectory(), but if the directory has already been written once, it is relocated to the end of the file, in case it has changed in size. Note that this will result in the loss of the previously used directory space.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFRewriteDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFRewriteDirectory`](../image.lm2#L80909):**

```lm2
image\tiff\libtiff\TIFFRewriteDirectory(input_arg1)
```

**C implementation:** [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-482)

Source: [tif_dirwrite.c:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-476) · [tiffio.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-459) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dirwrite.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-482)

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

**Call shape [`TIFFScanlineSize`](../image.lm2#L81042):**

```lm2
image\tiff\libtiff\TIFFScanlineSize(input_tif)
```

**C implementation:** [tif_strip.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-377)

Source: [tiffio.h:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-398) · [LMX adapter: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1a6ec3c9113a2c9e"></a>
## `TIFFScanlineSize64`

Return the number of bytes to read/write in a call to one of the scanline-oriented i/o routines. Note that this number may be 1/samples-per-pixel if data is stored as separate planes. The ScanlineSize in case of YCbCrSubsampling is defined as the strip size divided by the strip height, i.e. the size of a pack of vertical subsampling lines divided by vertical subsampling. It should thus make sense when multiplied by a multiple of vertical subsampling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFScanlineSize64 ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFScanlineSize64`](../image.lm2#L81092):**

```lm2
image\tiff\libtiff\TIFFScanlineSize64(input_tif)
```

**C implementation:** [tif_strip.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-291)

Source: [tif_strip.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-281) · [tiffio.h:397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-397) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_be2bc553eb1ac087"></a>
## `TIFFSetClientInfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `@` | Application pointer stored in the named client-information entry. † |
| `arg3` | `const: @char` | Name identifying a client-information entry on this TIFF handle. † |

```c
extern void TIFFSetClientInfo ( TIFF * , void * , const char * )
```

**Native result:** `void`.

**Call shape [`TIFFSetClientInfo`](../image.lm2#L79860):**

```lm2
image\tiff\libtiff\TIFFSetClientInfo(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

Source: [tiffio.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-382) · [LMX adapter: image.lm2:79852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79852) · [tif_extension.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_extension.c&lang=en#line-78)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_93c995472fb61b11"></a>
## `TIFFSetClientdata`

Set open file's clientdata, and return previous value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `thandle_t` | Replacement client I/O handle stored in the TIFF object. † |

**LMX result type:** `thandle_t`.

```c
extern thandle_t TIFFSetClientdata ( TIFF * , thandle_t )
```

**Native result:** `thandle_t`.

**Call shape [`TIFFSetClientdata`](../image.lm2#L80011):**

```lm2
image\tiff\libtiff\TIFFSetClientdata(input_arg1 input_arg2)
```

**C implementation:** [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-840)

Source: [tif_open.c:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-837) · [tiffio.h:418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-418) · [LMX adapter: image.lm2:80003](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80003) · [tif_open.c:840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ab883e94cc4792b6"></a>
## `TIFFSetDirectory`

Set the n-th directory as the current directory. NB: Directories are numbered starting at 0.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `tdir_t` | Zero-based directory index to make current. † |

**LMX result type:** `int`.

```c
extern int TIFFSetDirectory ( TIFF * , tdir_t )
```

**Native result:** `int`.

**Call shape [`TIFFSetDirectory`](../image.lm2#L79990):**

```lm2
image\tiff\libtiff\TIFFSetDirectory(input_arg1 input_arg2)
```

**C implementation:** [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2094)

Source: [tif_dir.c:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2090) · [tiffio.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-450) · [LMX adapter: image.lm2:79982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79982) · [tif_dir.c:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2094)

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

**Call shape [`TIFFSetErrorHandler`](../image.lm2#L79173):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandler(input_arg1)
```

**C implementation:** [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

Source: [tiffio.h:506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-506) · [LMX adapter: image.lm2:79168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79168) · [tif_error.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-32)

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

**Call shape [`TIFFSetErrorHandlerExt`](../image.lm2#L79158):**

```lm2
image\tiff\libtiff\TIFFSetErrorHandlerExt(input_arg1)
```

**C implementation:** [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

Source: [tiffio.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-507) · [LMX adapter: image.lm2:79153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79153) · [tif_error.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_error.c&lang=en#line-39)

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

Source: [tiffio.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-453) · [LMX description: knowledge_extra_libtiff.lmx:207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-207) · [tif_dir.c:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1167)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c99669b805e2d0d7"></a>
## `TIFFSetFileName`

Set the file name.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @char` | Replacement file name used by the TIFF handle. † |

**LMX result type:** `const: @char`.

```c
extern const char * TIFFSetFileName ( TIFF * , const char * )
```

**Native result:** `const char *`.

**Call shape [`TIFFSetFileName`](../image.lm2#L79764):**

```lm2
image\tiff\libtiff\TIFFSetFileName(input_arg1 input_arg2)
```

**C implementation:** [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-810)

Source: [tif_open.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-807) · [tiffio.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-497) · [LMX adapter: image.lm2:79756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79756) · [tif_open.c:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-810)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_53024d794b1ce445"></a>
## `TIFFSetFileno`

Set open file's I/O descriptor, and return previous value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Replacement file descriptor stored in the TIFF handle. † |

**LMX result type:** `int`.

```c
extern int TIFFSetFileno ( TIFF * , int )
```

**Native result:** `int`.

**Call shape [`TIFFSetFileno`](../image.lm2#L79799):**

```lm2
image\tiff\libtiff\TIFFSetFileno(input_arg1 input_arg2)
```

**C implementation:** [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-825)

Source: [tif_open.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-822) · [tiffio.h:416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-416) · [LMX adapter: image.lm2:79791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79791) · [tif_open.c:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-825)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e5328a2d35478bd7"></a>
## `TIFFSetMode`

Return read/write mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Replacement low-level file access mode. † |

**LMX result type:** `int`.

```c
extern int TIFFSetMode ( TIFF * , int )
```

**Native result:** `int`.

**Call shape [`TIFFSetMode`](../image.lm2#L79806):**

```lm2
image\tiff\libtiff\TIFFSetMode(input_arg1 input_arg2)
```

**C implementation:** [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-855)

Source: [tif_open.c:852](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-852) · [tiffio.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-420) · [LMX adapter: image.lm2:79791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79791) · [tif_open.c:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_open.c&lang=en#line-855)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_f7611985755f4d20"></a>
## `TIFFSetSubDirectory`

Set the current directory to be the directory located at the specified file offset. This interface is used mainly to access directories linked with the SubIFD tag (e.g. thumbnail images).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint64_t` | File byte offset of the directory to read or select. † |

**LMX result type:** `int`.

```c
extern int TIFFSetSubDirectory ( TIFF * , uint64_t )
```

**Native result:** `int`.

**Call shape [`TIFFSetSubDirectory`](../image.lm2#L80541):**

```lm2
image\tiff\libtiff\TIFFSetSubDirectory(input_arg1 input_arg2)
```

**C implementation:** [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2190)

Source: [tif_dir.c:2184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2184) · [tiffio.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-451) · [LMX adapter: image.lm2:80532](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80532) · [tif_dir.c:2190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2190)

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

**Call shape [`TIFFSetTagExtender`](../image.lm2#L79200):**

```lm2
image\tiff\libtiff\TIFFSetTagExtender(input_arg1)
```

**C implementation:** [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

Source: [tiffio.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-556) · [LMX adapter: image.lm2:79195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79195) · [tif_dir.c:1716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1716)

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

**Call shape [`TIFFSetWarningHandler`](../image.lm2#L79178):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandler(input_arg1)
```

**C implementation:** [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

Source: [tiffio.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-508) · [LMX adapter: image.lm2:79168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79168) · [tif_warning.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-32)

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

**Call shape [`TIFFSetWarningHandlerExt`](../image.lm2#L79163):**

```lm2
image\tiff\libtiff\TIFFSetWarningHandlerExt(input_arg1)
```

**C implementation:** [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

Source: [tiffio.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-509) · [LMX adapter: image.lm2:79153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79153) · [tif_warning.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-39)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_faa83f12d3a96423"></a>
## `TIFFSetWriteOffset`

Set the current write offset. This should only be used to set the offset to a known previous location (very carefully), or to 0 so that the next write gets appended to the end of the file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `off` | `toff_t` | File byte offset where subsequent encoded data is written. † |

```c
extern void TIFFSetWriteOffset ( TIFF * tif , toff_t off )
```

**Native result:** `void`.

**Call shape [`TIFFSetWriteOffset`](../image.lm2#L80043):**

```lm2
image\tiff\libtiff\TIFFSetWriteOffset(input_tif input_off)
```

**C implementation:** [tif_write.c:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1022)

Source: [tif_write.c:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-1016) · [tiffio.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-590) · [LMX adapter: image.lm2:80035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80035)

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

**Call shape [`TIFFSetupStrips`](../image.lm2#L80914):**

```lm2
image\tiff\libtiff\TIFFSetupStrips(input_arg1)
```

**C implementation:** [tif_write.c:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-587)

Source: [tiffio.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-442) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799)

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

**Call shape [`TIFFStripSize`](../image.lm2#L81047):**

```lm2
image\tiff\libtiff\TIFFStripSize(input_tif)
```

**C implementation:** [tif_strip.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-238)

Source: [tiffio.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-402) · [LMX adapter: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_aae128034e23d557"></a>
## `TIFFStripSize64`

Compute the # bytes in a (row-aligned) strip.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFStripSize64 ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFStripSize64`](../image.lm2#L81098):**

```lm2
image\tiff\libtiff\TIFFStripSize64(input_tif)
```

<details>
<summary>Details from the library documentation</summary>

Note that if RowsPerStrip is larger than the
recorded ImageLength, then the strip size is
truncated to reflect the actual space required
to hold the strip.

</details>

**C implementation:** [tif_strip.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-230)

Source: [tif_strip.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-222) · [tiffio.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-401) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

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

**Call shape [`TIFFSwabArrayOfDouble`](../image.lm2#L80565):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfDouble(input_dp input_n)
```

**C implementation:** [tif_swab.c:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-222)

Source: [tiffio.h:601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-601) · [LMX adapter: image.lm2:80559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80559)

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

**Call shape [`TIFFSwabArrayOfFloat`](../image.lm2#L80605):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfFloat(input_fp input_n)
```

**C implementation:** [tif_swab.c:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-180)

Source: [tiffio.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-600) · [LMX adapter: image.lm2:80599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80599)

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

**Call shape [`TIFFSwabArrayOfLong`](../image.lm2#L80627):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong(input_lp input_n)
```

**C implementation:** [tif_swab.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-117)

Source: [tiffio.h:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-598) · [LMX adapter: image.lm2:80621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80621)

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

**Call shape [`TIFFSwabArrayOfLong8`](../image.lm2#L80638):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfLong8(input_lp input_n)
```

**C implementation:** [tif_swab.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-138)

Source: [tiffio.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-599) · [LMX adapter: image.lm2:80632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80632)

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

**Call shape [`TIFFSwabArrayOfShort`](../image.lm2#L80616):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfShort(input_wp input_n)
```

**C implementation:** [tif_swab.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-81)

Source: [tiffio.h:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-596) · [LMX adapter: image.lm2:80610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80610)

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

**Call shape [`TIFFSwabArrayOfTriples`](../image.lm2#L80659):**

```lm2
image\tiff\libtiff\TIFFSwabArrayOfTriples(input_tp input_n)
```

**C implementation:** [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

Source: [tiffio.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-597) · [LMX adapter: image.lm2:80653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80653) · [tif_swab.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-99)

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

**Call shape [`TIFFSwabDouble`](../image.lm2#L81230):**

```lm2
image\tiff\libtiff\TIFFSwabDouble(input_arg1)
```

**C implementation:** [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

Source: [tiffio.h:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-595) · [LMX adapter: image.lm2:81226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81226) · [tif_swab.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-201)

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

**Call shape [`TIFFSwabFloat`](../image.lm2#L81239):**

```lm2
image\tiff\libtiff\TIFFSwabFloat(input_arg1)
```

**C implementation:** [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

Source: [tiffio.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-594) · [LMX adapter: image.lm2:81235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81235) · [tif_swab.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-165)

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

**Call shape [`TIFFSwabLong`](../image.lm2#L81258):**

```lm2
image\tiff\libtiff\TIFFSwabLong(input_arg1)
```

**C implementation:** [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

Source: [tiffio.h:592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-592) · [LMX adapter: image.lm2:81254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81254) · [tif_swab.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-45)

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

**Call shape [`TIFFSwabLong8`](../image.lm2#L81267):**

```lm2
image\tiff\libtiff\TIFFSwabLong8(input_arg1)
```

**C implementation:** [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

Source: [tiffio.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-593) · [LMX adapter: image.lm2:81263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81263) · [tif_swab.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_734fa8948d2118f0"></a>
## `TIFFSwabShort`

TIFF Library Bit & Byte Swapping Support.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@uint16_t` | Value or array whose byte order is reversed in place. † |

```c
extern void TIFFSwabShort ( uint16_t * )
```

**Native result:** `void`.

**Call shape [`TIFFSwabShort`](../image.lm2#L81249):**

```lm2
image\tiff\libtiff\TIFFSwabShort(input_arg1)
```

<details>
<summary>Details from the library documentation</summary>

XXX We assume short = 16-bits and long = 32-bits XXX

</details>

**C implementation:** [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-33)

Source: [tif_swab.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-25) · [tiffio.h:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-591) · [LMX adapter: image.lm2:81244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81244) · [tif_swab.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_swab.c&lang=en#line-33)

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

**Call shape [`TIFFTileRowSize`](../image.lm2#L81052):**

```lm2
image\tiff\libtiff\TIFFTileRowSize(input_tif)
```

**C implementation:** [tif_tile.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-215)

Source: [tiffio.h:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-408) · [LMX adapter: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8196b5263367e9b0"></a>
## `TIFFTileRowSize64`

Compute the # bytes in each row of a tile.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFTileRowSize64 ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFTileRowSize64`](../image.lm2#L81104):**

```lm2
image\tiff\libtiff\TIFFTileRowSize64(input_tif)
```

**C implementation:** [tif_tile.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-178)

Source: [tif_tile.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-175) · [tiffio.h:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-407) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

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

**Call shape [`TIFFTileSize`](../image.lm2#L81057):**

```lm2
image\tiff\libtiff\TIFFTileSize(input_tif)
```

**C implementation:** [tif_tile.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-246)

Source: [tiffio.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-410) · [LMX adapter: image.lm2:81032](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81032)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_1f5dab2d7c1602eb"></a>
## `TIFFTileSize64`

Compute the # bytes in a row-aligned tile.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFTileSize64 ( TIFF * tif )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFTileSize64`](../image.lm2#L81110):**

```lm2
image\tiff\libtiff\TIFFTileSize64(input_tif)
```

<a id="worked-capi_1f5dab2d7c1602eb"></a>
**LMX example · `TIFFTileSize64`**

Compare the result of `TIFFTileSize64` with a threshold of 16, including the boundary.

```lm2
uint64_t: measured := image\tiff\libtiff\TIFFTileSize64(tif)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [tif_tile.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-242)

Source: [tif_tile.c:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-239) · [tiffio.h:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-409) · [LMX adapter: image.lm2:81071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81071)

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

**Call shape [`TIFFUnRegisterCODEC`](../image.lm2#L81136):**

```lm2
image\tiff\libtiff\TIFFUnRegisterCODEC(input_arg1)
```

**C implementation:** [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

Source: [tiffio.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-318) · [LMX adapter: image.lm2:81132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-81132) · [tif_compress.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_compress.c&lang=en#line-256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8eda840c1ac7f599"></a>
## `TIFFUnlinkDirectory`

Unlink the specified directory from the directory chain.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `tdir_t` | One-based directory number to unlink from the main directory chain. † |

**LMX result type:** `int`.

```c
extern int TIFFUnlinkDirectory ( TIFF * , tdir_t )
```

**Native result:** `int`.

**Call shape [`TIFFUnlinkDirectory`](../image.lm2#L79998):**

```lm2
image\tiff\libtiff\TIFFUnlinkDirectory(input_arg1 input_arg2)
```

<details>
<summary>Details from the library documentation</summary>

Unlink the specified directory from the directory chain.

Note: First directory starts with number dirn=1. This is different to TIFFSetDirectory() where the first directory starts with zero.

</details>

**C implementation:** [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2274)

Source: [tif_dir.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2268) · [tiffio.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-452) · [LMX adapter: image.lm2:79982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79982) · [tif_dir.c:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-2274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_80116722000e87e3"></a>
## `TIFFUnsetField`

Clear the contents of the field in the internal structure.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `uint32_t` | TIFF tag identifier selecting the field. † |

**LMX result type:** `int`.

```c
extern int TIFFUnsetField ( TIFF * , uint32_t )
```

**Native result:** `int`.

**Call shape [`TIFFUnsetField`](../image.lm2#L80071):**

```lm2
image\tiff\libtiff\TIFFUnsetField(input_arg1 input_arg2)
```

**C implementation:** [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1181)

Source: [tif_dir.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1178) · [tiffio.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-455) · [LMX adapter: image.lm2:80063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80063) · [tif_dir.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6e9f2e354f94add4"></a>
## `TIFFVGetField`

Like TIFFGetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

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

**Native result:** `int`.

**Call shape [`TIFFVGetField`](../image.lm2#L80519):**

```lm2
image\tiff\libtiff\TIFFVGetField(input_tif input_tag input_ap)
```

**C implementation:** [tif_dir.c:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1624)

Source: [tif_dir.c:1618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1618) · [tiffio.h:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-389) · [LMX adapter: image.lm2:80508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c10f304ef092d5dd"></a>
## `TIFFVGetFieldDefaulted`

Like TIFFGetField, but return any default value if the tag is not present in the directory.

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

**Native result:** `int`.

**Call shape [`TIFFVGetFieldDefaulted`](../image.lm2#L80527):**

```lm2
image\tiff\libtiff\TIFFVGetFieldDefaulted(input_tif input_tag input_ap)
```

<details>
<summary>Details from the library documentation</summary>

NB:	We use the value in the directory, rather than
explicit values so that defaults exist only one
place in the library -- in TIFFDefaultDirectory.

</details>

**C implementation:** [tif_aux.c:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-308)

Source: [tif_aux.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_aux.c&lang=en#line-300) · [tiffio.h:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-391) · [LMX adapter: image.lm2:80508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_e0de4c18a277a747"></a>
## `TIFFVSetField`

Like TIFFSetField, but taking a varargs parameter list. This routine is useful for building higher-level interfaces on top of the library.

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

**Native result:** `int`.

**Call shape [`TIFFVSetField`](../image.lm2#L80504):**

```lm2
image\tiff\libtiff\TIFFVSetField(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1226)

Source: [tif_dir.c:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1220) · [tiffio.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-454) · [LMX adapter: image.lm2:80493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80493) · [tif_dir.c:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dir.c&lang=en#line-1226)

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

**Call shape [`TIFFVStripSize`](../image.lm2#L80093):**

```lm2
image\tiff\libtiff\TIFFVStripSize(input_tif input_nrows)
```

**C implementation:** [tif_strip.c:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-176)

Source: [tiffio.h:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-406) · [LMX adapter: image.lm2:80086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80086)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_ca5bede6ba017b51"></a>
## `TIFFVStripSize64`

Compute the # bytes in a variable height, row-aligned strip.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFVStripSize64 ( TIFF * tif , uint32_t nrows )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFVStripSize64`](../image.lm2#L80111):**

```lm2
image\tiff\libtiff\TIFFVStripSize64(input_tif input_nrows)
```

**C implementation:** [tif_strip.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-171)

Source: [tif_strip.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_strip.c&lang=en#line-168) · [tiffio.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-405) · [LMX adapter: image.lm2:80103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80103)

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

**Call shape [`TIFFVTileSize`](../image.lm2#L80099):**

```lm2
image\tiff\libtiff\TIFFVTileSize(input_tif input_nrows)
```

**C implementation:** [tif_tile.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-231)

Source: [tiffio.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-412) · [LMX adapter: image.lm2:80086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80086)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_c8578504c8149dad"></a>
## `TIFFVTileSize64`

Compute the # bytes in a variable length, row-aligned tile.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tif` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `nrows` | `uint32_t` | Number of image rows included in the requested strip or tile byte size. † |

**LMX result type:** `uint64_t`.

```c
extern uint64_t TIFFVTileSize64 ( TIFF * tif , uint32_t nrows )
```

**Native result:** `uint64_t`.

**Call shape [`TIFFVTileSize64`](../image.lm2#L80118):**

```lm2
image\tiff\libtiff\TIFFVTileSize64(input_tif input_nrows)
```

**C implementation:** [tif_tile.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-226)

Source: [tif_tile.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_tile.c&lang=en#line-223) · [tiffio.h:411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-411) · [LMX adapter: image.lm2:80103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80103)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_fed3a927e75c05ae"></a>
## `TIFFWarning`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg2` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarning ( const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 2 , 3 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarning`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

Source: [tiffio.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-502) · [LMX description: knowledge_extra_libtiff.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-248) · [tif_warning.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_5b4acd641e597672"></a>
## `TIFFWarningExt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `thandle_t` | Client handle supplied to the extended diagnostic handler. † |
| `arg2` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg3` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarningExt ( thandle_t , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarningExt`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

Source: [tiffio.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-504) · [LMX description: knowledge_extra_libtiff.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-249) · [tif_warning.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-63)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_3800512ee49a1863"></a>
## `TIFFWarningExtR`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `const: @char` | Module name prepended to the diagnostic message. † |
| `arg3` | `const: @char` | Printf-style format string for the diagnostic message. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
extern void TIFFWarningExtR ( TIFF * , const char * , const char * , ... ) TIFF_ATTRIBUTE ( ( __format__ ( __printf__ , 3 , 4 ) ) )
```

**Native result:** `void`.

**Call form `TIFFWarningExtR`:** variadic arguments require a finite typed specialization

**C implementation:** [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

Source: [tiffio.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-511) · [LMX description: knowledge_extra_libtiff.lmx:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_libtiff.lmx&lang=en#line-250) · [tif_warning.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_warning.c&lang=en#line-80)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_96404151f108f5b0"></a>
## `TIFFWriteBufferSetup`

Setup the raw data buffer used for encoding.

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

**Native result:** `int`.

**Call shape [`TIFFWriteBufferSetup`](../image.lm2#L79885):**

```lm2
image\tiff\libtiff\TIFFWriteBufferSetup(input_tif input_bp input_size)
```

**C implementation:** [tif_write.c:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-713)

Source: [tif_write.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-710) · [tiffio.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-441) · [LMX adapter: image.lm2:79865](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79865)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_8a2ec1a9c73af85f"></a>
## `TIFFWriteCheck`

Verify file is writable and that the directory information is setup properly. In doing the latter we also "freeze" the state of the directory so that important information is not changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |
| `arg2` | `int` | Whether the caller intends to write tiles rather than strips or scanlines. † |
| `arg3` | `const: @char` | Caller module name used in validation error messages. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteCheck ( TIFF * , int , const char * )
```

**Native result:** `int`.

**Call shape [`TIFFWriteCheck`](../image.lm2#L79833):**

```lm2
image\tiff\libtiff\TIFFWriteCheck(input_arg1 input_arg2 input_arg3)
```

**C implementation:** [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-641)

Source: [tif_write.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-635) · [tiffio.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-443) · [LMX adapter: image.lm2:79822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79822) · [tif_write.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-641)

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

**Call shape [`TIFFWriteCustomDirectory`](../image.lm2#L79977):**

```lm2
image\tiff\libtiff\TIFFWriteCustomDirectory(input_arg1 input_arg2)
```

**C implementation:** [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

Source: [tiffio.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-457) · [LMX adapter: image.lm2:79970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79970) · [tif_dirwrite.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-303)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_a919531025ef3d06"></a>
## `TIFFWriteDirectory`

Write the contents of the current directory to the specified file. This routine doesn't handle overwriting a directory with auxiliary storage that's been changed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@TIFF` | TIFF image-file handle and its directory/codec state. † |

**LMX result type:** `int`.

```c
extern int TIFFWriteDirectory ( TIFF * )
```

**Native result:** `int`.

**Call shape [`TIFFWriteDirectory`](../image.lm2#L80921):**

```lm2
image\tiff\libtiff\TIFFWriteDirectory(input_arg1)
```

<a id="worked-capi_a919531025ef3d06"></a>
**LMX example · `TIFFWriteDirectory`**

Compare the result of `TIFFWriteDirectory` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\tiff\libtiff\TIFFWriteDirectory(inputTIFF1)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-238)

Source: [tif_dirwrite.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-232) · [tiffio.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-456) · [LMX adapter: image.lm2:80799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80799) · [tif_dirwrite.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_dirwrite.c&lang=en#line-238)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_6b16e2d9fe14ac5b"></a>
## `TIFFWriteEncodedStrip`

Encode the supplied data and write it to the specified strip.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteEncodedStrip`](../image.lm2#L80229):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedStrip(input_tif input_strip input_data input_cc)
```

<details>
<summary>Details from the library documentation</summary>

NB: Image length must be setup before writing.

</details>

**C implementation:** [tif_write.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-249)

Source: [tif_write.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-243) · [tiffio.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-579) · [LMX adapter: image.lm2:80217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_617db38a761fd4a2"></a>
## `TIFFWriteEncodedTile`

Encode the supplied data and write it to the specified tile. There must be space for the data. The function clamps individual writes to a tile to the tile size, but does not (and can not) check that multiple writes to the same tile do not write more than tile size data.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteEncodedTile`](../image.lm2#L80281):**

```lm2
image\tiff\libtiff\TIFFWriteEncodedTile(input_tif input_tile input_data input_cc)
```

<details>
<summary>Details from the library documentation</summary>

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

</details>

**C implementation:** [tif_write.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-448)

Source: [tif_write.c:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-436) · [tiffio.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-583) · [LMX adapter: image.lm2:80267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80267)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_dcf0dd20aa8c5a8c"></a>
## `TIFFWriteRawStrip`

Write the supplied data to the specified strip.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteRawStrip`](../image.lm2#L80238):**

```lm2
image\tiff\libtiff\TIFFWriteRawStrip(input_tif input_strip input_data input_cc)
```

<a id="worked-capi_dcf0dd20aa8c5a8c"></a>
**LMX example · `TIFFWriteRawStrip`**

Collect the inputs of `TIFFWriteRawStrip` in one method description.

```lm2
ReadTIFFWriteRawStrip:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: strip
    @: data
    image\tiff\libtiff\tmsize_t: cc
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFWriteRawStrip(tif strip data cc)
```

Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

NB: Image length must be setup before writing.

</details>

**C implementation:** [tif_write.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-362)

Source: [tif_write.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-357) · [tiffio.h:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-581) · [LMX adapter: image.lm2:80217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_9c328cc646a8e45b"></a>
## `TIFFWriteRawTile`

Write the supplied data to the specified strip. There must be space for the data; we don't check if strips overlap!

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteRawTile`](../image.lm2#L80291):**

```lm2
image\tiff\libtiff\TIFFWriteRawTile(input_tif input_tile input_data input_cc)
```

<a id="worked-capi_9c328cc646a8e45b"></a>
**LMX example · `TIFFWriteRawTile`**

Collect the inputs of `TIFFWriteRawTile` in one method description.

```lm2
ReadTIFFWriteRawTile:
    @image\tiff\libtiff\TIFF: tif
    uint32_t: tile
    @: data
    image\tiff\libtiff\tmsize_t: cc
    return: image\tiff\libtiff\tmsize_t
    run:
        return: image\tiff\libtiff\TIFFWriteRawTile(tif tile data cc)
```

Calling `run` yields a `tmsize_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

NB: Image length must be setup before writing; this
interface does not support automatically growing
the image on each write (as TIFFWriteScanline does).

</details>

**C implementation:** [tif_write.c:567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-567)

Source: [tif_write.c:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-558) · [tiffio.h:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-585) · [LMX adapter: image.lm2:80267](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80267)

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

**Call shape [`TIFFWriteScanline`](../image.lm2#L79909):**

```lm2
image\tiff\libtiff\TIFFWriteScanline(input_tif input_buf input_row input_sample)
```

**C implementation:** [tif_write.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-47)

Source: [tiffio.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-477) · [LMX adapter: image.lm2:79890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79890)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_19ec7bf35183aa91"></a>
## `TIFFWriteTile`

Write and compress a tile of data. The tile is selected by the (x,y,z,s) coordinates.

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

**Native result:** `tmsize_t`.

**Call shape [`TIFFWriteTile`](../image.lm2#L79939):**

```lm2
image\tiff\libtiff\TIFFWriteTile(input_tif input_buf input_x input_y input_z input_s)
```

**C implementation:** [tif_write.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-421)

Source: [tif_write.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_write.c&lang=en#line-417) · [tiffio.h:564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-564) · [LMX adapter: image.lm2:79914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_b89f3b03741355b3"></a>
## `TIFFXYZToRGB`

Convert color value from the XYZ space to RGB.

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

**Native result:** `void`.

**Call shape [`TIFFXYZToRGB`](../image.lm2#L79563):**

```lm2
image\tiff\libtiff\TIFFXYZToRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-89)

Source: [tif_color.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-86) · [tiffio.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-641) · [LMX adapter: image.lm2:79550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79550) · [tif_color.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-89)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)


<a id="method-capi_64f7e6315e64ab2c"></a>
## `TIFFYCbCrToRGBInit`

Initialize the YCbCr->RGB conversion tables. The conversion is done according to the 6.0 spec:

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

**Native result:** `int`.

**Call shape [`TIFFYCbCrToRGBInit`](../image.lm2#L79707):**

```lm2
image\tiff\libtiff\TIFFYCbCrToRGBInit(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-251)

Source: [tif_color.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-235) · [tiffio.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-644) · [LMX adapter: image.lm2:79698](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79698) · [tif_color.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-251)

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

**Call shape [`TIFFYCbCrtoRGB`](../image.lm2#L79725):**

```lm2
image\tiff\libtiff\TIFFYCbCrtoRGB(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**C implementation:** [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

Source: [tiffio.h:645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-645) · [LMX adapter: image.lm2:79712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79712) · [tif_color.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_color.c&lang=en#line-199)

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

**Call shape [`XYZtoRGB24`](../image.lm2#L80594):**

```lm2
image\tiff\libtiff\XYZtoRGB24(input_arg1 input_arg2)
```

**C implementation:** [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

Source: [tiffio.h:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-618) · [LMX adapter: image.lm2:80588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80588) · [tif_luv.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-858)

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

**Call shape [`uv_decode`](../image.lm2#L80554):**

```lm2
image\tiff\libtiff\uv_decode(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_1487229d27c7dc59"></a>
**LMX example · `uv_decode`**

Compare the result of `uv_decode` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\tiff\libtiff\uv_decode(inputDouble1 inputDouble2 inputInt3)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

Source: [tiffio.h:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-619) · [LMX adapter: image.lm2:80546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-80546) · [tif_luv.c:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-993)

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

**Call shape [`uv_encode`](../image.lm2#L79499):**

```lm2
image\tiff\libtiff\uv_encode(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_1d060f56690b4b9b"></a>
**LMX example · `uv_encode`**

Compare the result of `uv_encode` with a reference value `expected` of the same type.

```lm2
int:
    observed := image\tiff\libtiff\uv_encode(inputDouble1 inputDouble2 inputInt3)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

Source: [tiffio.h:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftiffio.h&lang=en#line-631) · [LMX adapter: image.lm2:79491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-79491) · [tif_luv.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibtiff%2Flibtiff%2Ftif_luv.c&lang=en#line-962)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: TIFF](https://en.wikipedia.org/wiki/TIFF) · [Repository: libtiff](https://gitlab.com/libtiff/libtiff)
