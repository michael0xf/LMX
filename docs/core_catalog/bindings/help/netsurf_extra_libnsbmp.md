# netsurf_extra:libnsbmp — method reference

Pinned source version: `0.1.7`. License: MIT.

<a id="example"></a>
## LMX example · `ico_find`

An ICO collection contains images at 16 × 16 and 32 × 32. Select the icon for a 32 × 32 area.

```lm2
SelectIcon:
    @image\libnsbmp\ico_collection: icons
    return: @image\libnsbmp\bmp_image
    run:
        uint16_t: width := 32
        uint16_t: height := 32
        return: image\libnsbmp\ico_find(icons width height)
```

The result points to the matching image in the collection. Keep the collection and source bytes alive while using the icon.

[`ico_find`](#method-capi_f7586062245cbde5)

## Practical examples

- [Decode a BMP pixel to RGBA](#scenario-more_data_nsbmp_pixel)

## Function examples

[`bmp_analyse`](#worked-capi_8759baff11e227d5)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_8759baff11e227d5"></a>
## `bmp_analyse`

Analyse a BMP prior to decoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bmp` | `@bmp_image` | the BMP image to analyse. |
| `size` | `size_t` | The size of data in cdata. |
| `data` | `@uint8_t` | The bitmap source data. |

**LMX result type:** `bmp_result`.

```c
bmp_result bmp_analyse ( bmp_image * bmp , size_t size , uint8_t * data )
```

**Result:** BMP_OK on success or error code on faliure.

**Call shape [`bmp_analyse`](../image.lm2#L66657):**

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

**C implementation:** [libnsbmp.c:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1239)

Source: [libnsbmp.c:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1238) · [libnsbmp.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-161) · [LMX adapter: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66646) · [libnsbmp.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-175) · [LMX adapter: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66646)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:175 (libnsbmp: bmp_analyse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-175) · [LMX adapter: image.lm2:66646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66646)


<a id="method-capi_34ba4595c35d5d30"></a>
## `bmp_create`

Initialises bitmap ready for analysing the bitmap.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bmp` | `@bmp_image` | The Bitmap to initialise |
| `callbacks` | `@bmp_bitmap_callback_vt` | The callbacks the library will call on operations. |

**LMX result type:** `bmp_result`.

```c
bmp_result bmp_create ( bmp_image * bmp , bmp_bitmap_callback_vt * callbacks )
```

**Result:** BMP_OK on success or appropriate error code.

**Call shape [`bmp_create`](../image.lm2#L66641):**

```lm2
image\libnsbmp\bmp_create(input_bmp input_callbacks)
```

<details>
<summary>Details from the library documentation</summary>

exported interface documented in libnsbmp.h

</details>

**C implementation:** [libnsbmp.c:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1215)

Source: [libnsbmp.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1213) · [libnsbmp.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-142) · [LMX adapter: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66632) · [libnsbmp.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-149) · [LMX adapter: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66632)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:149 (libnsbmp: bmp_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-149) · [LMX adapter: image.lm2:66632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66632)


<a id="method-capi_61e3e1c3a25bfd45"></a>
## `bmp_decode`

Decode a BMP

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bmp` | `@bmp_image` | the BMP image to decode |

**LMX result type:** `bmp_result`.

```c
bmp_result bmp_decode ( bmp_image * bmp )
```

**Result:** BMP_OK on success

**Call shape [`bmp_decode`](../image.lm2#L66729):**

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

**C implementation:** [libnsbmp.c:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1276)

Source: [libnsbmp.c:1275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1275) · [libnsbmp.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-192) · [LMX adapter: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66722) · [libnsbmp.h:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-202) · [LMX adapter: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66722)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:202 (libnsbmp: bmp_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-202) · [LMX adapter: image.lm2:66722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66722)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsbmp_pixel.lm3&lang=en&ref=main#line-1)


<a id="method-capi_a70ae5a64bd1bfb3"></a>
## `bmp_decode_trans`

Decode a BMP using "limited transparency"

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bmp` | `@bmp_image` | the BMP image to decode |
| `transparent_colour` | `uint32_t` | Replacement background colour for pixels matching the first-pixel transparency index in the limited-transparency mode. † |

**LMX result type:** `bmp_result`.

```c
bmp_result bmp_decode_trans ( bmp_image * bmp , uint32_t transparent_colour )
```

**Result:** BMP_OK on success

**Call shape [`bmp_decode_trans`](../image.lm2#L66672):**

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

**C implementation:** [libnsbmp.c:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1343)

Source: [libnsbmp.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1342) · [libnsbmp.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-204) · [LMX adapter: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662) · [libnsbmp.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-220) · [LMX adapter: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662) · [libnsbmp.c:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1342) · [libnsbmp.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-204) · [LMX adapter: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:220 (libnsbmp: bmp_decode_trans)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-220) · [LMX adapter: image.lm2:66662](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66662)


<a id="method-capi_ddb85dd0680666f7"></a>
## `bmp_finalise`

Finalise a BMP prior to destruction.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bmp` | `@bmp_image` | the BMP image to finalise. |

```c
void bmp_finalise ( bmp_image * bmp )
```

**Native result:** `void`.

**Call shape [`bmp_finalise`](../image.lm2#L66738):**

```lm2
image\libnsbmp\bmp_finalise(input_bmp)
```

<details>
<summary>Details from the library documentation</summary>

exported interface documented in libnsbmp.h

</details>

**C implementation:** [libnsbmp.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1378)

Source: [libnsbmp.c:1377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1377) · [libnsbmp.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-234) · [LMX adapter: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66733) · [libnsbmp.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-239) · [LMX adapter: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66733)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:239 (libnsbmp: bmp_finalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-239) · [LMX adapter: image.lm2:66733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66733)


<a id="method-capi_2baf7620b7ee73b3"></a>
## `ico_analyse`

Analyse an ICO prior to decoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ico` | `@ico_collection` | the ICO image to analyse |
| `size` | `size_t` | The size of data in cdata. |
| `data` | `@uint8_t` | The bitmap source data. |

**LMX result type:** `bmp_result`.

```c
bmp_result ico_analyse ( ico_collection * ico , size_t size , uint8_t * data )
```

**Result:** BMP_OK on success

**Call shape [`ico_analyse`](../image.lm2#L66702):**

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

**C implementation:** [libnsbmp.c:1261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1261)

Source: [libnsbmp.c:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1260) · [libnsbmp.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-177) · [LMX adapter: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66691) · [libnsbmp.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-190) · [LMX adapter: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66691)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:190 (libnsbmp: ico_analyse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-190) · [LMX adapter: image.lm2:66691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66691)


<a id="method-capi_f46fc262fa2a4665"></a>
## `ico_collection_create`

Initialises icon ready for analysing the icon

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ico` | `@ico_collection` | Caller-provided icon-collection state initialized with the bitmap callbacks. † |
| `callbacks` | `@bmp_bitmap_callback_vt` | The callbacks the library will call on operations. |

**LMX result type:** `bmp_result`.

```c
bmp_result ico_collection_create ( ico_collection * ico , bmp_bitmap_callback_vt * callbacks )
```

**Result:** BMP_OK on success or appropriate error code.

**Call shape [`ico_collection_create`](../image.lm2#L66686):**

```lm2
image\libnsbmp\ico_collection_create(input_ico input_callbacks)
```

<details>
<summary>Details from the library documentation</summary>

exported interface documented in libnsbmp.h

</details>

**C implementation:** [libnsbmp.c:1227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1227)

Source: [libnsbmp.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1225) · [libnsbmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-151) · [LMX adapter: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66677) · [libnsbmp.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-158) · [LMX adapter: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66677) · [libnsbmp.c:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1225) · [libnsbmp.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-151) · [LMX adapter: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66677)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:158 (libnsbmp: ico_collection_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-158) · [LMX adapter: image.lm2:66677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66677)


<a id="method-capi_84657458d9a27d69"></a>
## `ico_finalise`

Finalise an ICO prior to destruction.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ico` | `@ico_collection` | the ICO image to finalise, |

```c
void ico_finalise ( ico_collection * ico )
```

**Native result:** `void`.

**Call shape [`ico_finalise`](../image.lm2#L66748):**

```lm2
image\libnsbmp\ico_finalise(input_ico)
```

<details>
<summary>Details from the library documentation</summary>

exported interface documented in libnsbmp.h

</details>

**C implementation:** [libnsbmp.c:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1390)

Source: [libnsbmp.c:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1389) · [libnsbmp.h:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-241) · [LMX adapter: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66743) · [libnsbmp.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-246) · [LMX adapter: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66743)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:246 (libnsbmp: ico_finalise)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-246) · [LMX adapter: image.lm2:66743](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66743)


<a id="method-capi_f7586062245cbde5"></a>
## `ico_find`

Finds the closest BMP within an ICO collection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ico` | `@ico_collection` | the ICO collection to examine |
| `width` | `uint16_t` | the preferred width (0 to use ICO header width) |
| `height` | `uint16_t` | the preferred height (0 to use ICO header height) |

**LMX result type:** `@bmp_image`.

```c
bmp_image * ico_find ( ico_collection * ico , uint16_t width , uint16_t height )
```

**Native result:** `bmp_image *`.

**Call shape [`ico_find`](../image.lm2#L66717):**

```lm2
image\libnsbmp\ico_find(input_ico input_width input_height)
```

<details>
<summary>Details from the library documentation</summary>

This function finds the BMP with dimensions as close to a specified set
as possible from the images in the collection.

exported interface documented in libnsbmp.h

</details>

**C implementation:** [libnsbmp.c:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1352)

Source: [libnsbmp.c:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Fsrc%2Flibnsbmp.c&lang=en#line-1351) · [libnsbmp.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-222) · [LMX adapter: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66707) · [libnsbmp.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-232) · [LMX adapter: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66707)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: BMP file format](https://en.wikipedia.org/wiki/BMP_file_format) · [C source: libnsbmp.h:232 (libnsbmp: ico_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsbmp%2Finclude%2Flibnsbmp.h&lang=en#line-232) · [LMX adapter: image.lm2:66707](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66707)
