# bundles_extra:cute_png — method reference

Pinned source version: `1.06`. License: zlib (selected alternative; public-domain alternative also retained).

<a id="example"></a>
## LMX example · `cp_inflate`

The DEFLATE block contains the hexadecimal bytes `01 03 00 FC FF 61 62 63`. Reserve three bytes for the output.

```lm2
UnpackLetters:
    @: block
    @: letters
    return: int
    run:
        int: packedBytes 8
        int: capacity 3
        return: image\cute_png\cp_inflate(block packedBytes letters capacity)
```

On a return value of 1, `letters` contains `abc`. The first five input bytes described the block and its length.

[`cp_inflate`](#method-capi_aaeba1d4aaa853bc)

## Practical examples

- [Premultiply PNG colour by opacity](#scenario-more_systems_cute_png_alpha)

## Function examples

[`cp_make_atlas`](#worked-capi_51dcaf983d581812)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9686327f68b1fc15"></a>
## `cp_default_save_atlas`

A decent "default" function, ready to use out-of-the-box. Saves out an easy to parse text formatted info file along with an atlas image. `names` param can be optionally NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out_path_image` | `const_char_ptr` | Output path for the PNG atlas image. † |
| `out_path_atlas_txt` | `const_char_ptr` | Output path for the text file describing atlas image placements. † |
| `atlas` | `@const_cp_image_t` | Completed atlas pixel image to write. † |
| `imgs` | `@const_cp_atlas_image_t` | Atlas placement records describing each packed source image. † |
| `img_count` | `int` | Number of image placement records to write. † |
| `names` | `const_char_ptr_ptr` | Image-name array corresponding by index to the atlas placement records. † |

**LMX result type:** `int`.

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

**Native result:** `int`.

**Call shape [`cp_default_save_atlas`](../image.lm2#L2453):**

```lm2
image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
```

**Implementation in header:** [cute_png.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1909)

Source: [cute_png.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L163) · [cute_png.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_97f6352b0124b7f7"></a>
## `cp_depallete_indexed_image`

converts paletted image into a standard RGBA image call free on cp_image_t::pix when done

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@cp_indexed_image_t` | Indexed image containing its dimensions, palette and per-pixel palette indices. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_depallete_indexed_image ( cp_indexed_image_t * img )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_depallete_indexed_image`](../image.lm2#L2586):**

```lm2
image\cute_png\cp_depallete_indexed_image(input_img)
```

**Implementation in header:** [cute_png.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1551)

Source: [cute_png.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L185) · [cute_png.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L187)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_87b5c4379f0af786"></a>
## `cp_flip_image_horizontal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

```c
void cp_flip_image_horizontal ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_flip_image_horizontal`](../image.lm2#L2563):**

```lm2
image\cute_png\cp_flip_image_horizontal(input_img)
```

**Implementation in header:** [cute_png.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1359)

Source: [cute_png.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L173)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_abf6533300e25000"></a>
## `cp_free_indexed_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@cp_indexed_image_t` | Indexed image containing its dimensions, palette and per-pixel palette indices. † |

```c
void cp_free_indexed_png ( cp_indexed_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_free_indexed_png`](../image.lm2#L2594):**

```lm2
image\cute_png\cp_free_indexed_png(input_img)
```

**Implementation in header:** [cute_png.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1544)

Source: [cute_png.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L183)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_4f6ded70ef9f9e9e"></a>
## `cp_free_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

```c
void cp_free_png ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_free_png`](../image.lm2#L2568):**

```lm2
image\cute_png\cp_free_png(input_img)
```

**Implementation in header:** [cute_png.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1352)

Source: [cute_png.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L172)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_aaeba1d4aaa853bc"></a>
## `cp_inflate`

return 1 for success, 0 for failures

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@` | Input DEFLATE-compressed bytes to decompress. † |
| `in_bytes` | `int` | Number of compressed input bytes available. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `out_bytes` | `int` | Capacity of the decompressed output buffer in bytes. † |

**LMX result type:** `int`.

```c
int cp_inflate ( void * in , int in_bytes , void * out , int out_bytes )
```

**Native result:** `int`.

**Call shape [`cp_inflate`](../image.lm2#L2543):**

```lm2
image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
```

**Implementation in header:** [cute_png.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-661)

Source: [cute_png.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L141) · [cute_png.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c045a2adb353bc95"></a>
## `cp_load_blank`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `int` | Width of the new blank image in pixels. † |
| `h` | `int` | Height of the new blank image in pixels. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_load_blank ( int w , int h )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_blank`](../image.lm2#L2431):**

```lm2
image\cute_png\cp_load_blank(input_w input_h)
```

**Implementation in header:** [cute_png.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1332)

Source: [cute_png.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L171)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png`](../image.lm2#L2359):**

```lm2
image\cute_png\cp_load_indexed_png(input_file_name)
```

**Implementation in header:** [cute_png.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1407)

Source: [cute_png.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L178) · [cute_png.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const_void_ptr` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |

**LMX result type:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png_mem`](../image.lm2#L2488):**

```lm2
image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
```

**Implementation in header:** [cute_png.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1445)

Source: [cute_png.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L182)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_load_png ( const char * file_name )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png`](../image.lm2#L2347):**

```lm2
image\cute_png\cp_load_png(input_file_name)
```

**Implementation in header:** [cute_png.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1341)

Source: [cute_png.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L167) · [cute_png.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const_void_ptr` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png_mem`](../image.lm2#L2477):**

```lm2
image\cute_png\cp_load_png_mem(input_png_data input_png_length)
```

**Implementation in header:** [cute_png.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1217)

Source: [cute_png.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L170)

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
        image\cute_png\cp_image_t: pixels image\cute_png\cp_load_png_mem(@SystemsFixtures\png[0] length(SystemsFixtures\png))
        Standard\assert(pixels\pix != 0 && pixels\w = 2 && pixels\h = 1)
        image\cute_png\cp_premultiply(@pixels)
        Standard\assert(pixels\pix[0]\r = 255 && pixels\pix[0]\a = 255)
        Standard\assert(pixels\pix[1]\g = 128 && pixels\pix[1]\a = 128)
        image\cute_png\cp_saved_png_t: encoded image\cute_png\cp_save_png_to_memory(@pixels)
        Standard\assert(encoded\data != 0 && encoded\size > 0)
        image\cute_png\cp_image_t: restored image\cute_png\cp_load_png_mem(encoded\data encoded\size)
        Standard\assert(restored\pix != 0 && restored\w = 2 && restored\h = 1)
        Standard\assert(Standard\memcmp(restored\pix pixels\pix 8) = 0)
        image\cute_png\cp_free_png(@restored)
        Standard\free(encoded\data)
        image\cute_png\cp_free_png(@pixels)
        Standard\puts("premultiplied green = 128; alpha = 128")
        return: 0
```

The translucent pixel’s green channel changes from 255 to 128 while alpha stays 128. Encoding and decoding PNG preserves these bytes.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

Reads the w/h of the png without doing any other decompression or parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const_void_ptr` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |
| `w` | `@int` | Receives the PNG image width in pixels. † |
| `h` | `@int` | Receives the PNG image height in pixels. † |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

**Native result:** `void`.

**Call shape [`cp_load_png_wh`](../image.lm2#L2504):**

```lm2
image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
```

**Implementation in header:** [cute_png.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1380)

Source: [cute_png.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L175) · [cute_png.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlasWidth` | `int` | Requested atlas width in pixels. † |
| `atlasHeight` | `int` | Requested atlas height in pixels. † |
| `pngs` | `@const_cp_image_t` | Array of source pixel images to pack into the atlas. † |
| `png_count` | `int` | Number of source images to pack. † |
| `imgs_out` | `@cp_atlas_image_t` | Destination array receiving each image's placement and texture-coordinate bounds in the atlas. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_make_atlas`](../image.lm2#L2526):**

```lm2
image\cute_png\cp_make_atlas(input_atlasWidth input_atlasHeight input_pngs input_png_count input_imgs_out)
```

<a id="worked-capi_51dcaf983d581812"></a>
**LMX example · `cp_make_atlas`**

Collect the inputs of `cp_make_atlas` in one method description.

```lm2
ReadCpMakeAtlas:
    int: atlasWidth
    int: atlasHeight
    @image\cute_png\const_cp_image_t: pngs
    int: png_count
    @image\cute_png\cp_atlas_image_t: imgs_out
    return: image\cute_png\cp_image_t
    run:
        return: image\cute_png\cp_make_atlas(atlasWidth atlasHeight pngs png_count imgs_out)
```

Calling `run` yields a `cp_image_t` value that another method of the same input type can receive.

**Implementation in header:** [cute_png.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1706)

Source: [cute_png.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L157) · [cute_png.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L161)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_1a750512c208ee2c"></a>
## `cp_premultiply`

Pre-process the pixels to transform the image data to a premultiplied alpha format. Resource: http://www.essentialmath.com/GDC2015/VanVerth_Jim_DoingMathwRGB.pdf

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

```c
void cp_premultiply ( cp_image_t * img )
```

**Native result:** `void`.

**Call shape [`cp_premultiply`](../image.lm2#L2575):**

```lm2
image\cute_png\cp_premultiply(input_img)
```

**Implementation in header:** [cute_png.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1654)

Source: [cute_png.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L189) · [cute_png.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L191)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `img` | `@const_cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

**LMX result type:** `int`.

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Native result:** `int`.

**Call shape [`cp_save_png`](../image.lm2#L2465):**

```lm2
image\cute_png\cp_save_png(input_file_name input_img)
```

**Implementation in header:** [cute_png.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1058)

Source: [cute_png.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L143)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `@const_cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

**LMX result type:** `cp_saved_png_t`.

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

**Native result:** `cp_saved_png_t`.

**Call shape [`cp_save_png_to_memory`](../image.lm2#L2554):**

```lm2
image\cute_png\cp_save_png_to_memory(input_img)
```

**Implementation in header:** [cute_png.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1020)

Source: [cute_png.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L153) · [cute_png.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_png.h#L155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)
