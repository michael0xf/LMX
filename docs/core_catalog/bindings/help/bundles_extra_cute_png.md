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
        int: packedBytes := 8
        int: capacity := 3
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
| `out_path_image` | `const: @char` | Output path for the PNG atlas image. † |
| `out_path_atlas_txt` | `const: @char` | Output path for the text file describing atlas image placements. † |
| `atlas` | `const: @cp_image_t` | Completed atlas pixel image to write. † |
| `imgs` | `const: @cp_atlas_image_t` | Atlas placement records describing each packed source image. † |
| `img_count` | `int` | Number of image placement records to write. † |
| `names` | `const: @@char` | Image-name array corresponding by index to the atlas placement records. † |

**LMX result type:** `int`.

```c
int cp_default_save_atlas ( const char * out_path_image , const char * out_path_atlas_txt , const cp_image_t * atlas , const cp_atlas_image_t * imgs , int img_count , const char * * names )
```

**Native result:** `int`.

**Call shape [`cp_default_save_atlas`](../image.lm2#L2378):**

```lm2
image\cute_png\cp_default_save_atlas(input_out_path_image input_out_path_atlas_txt input_atlas input_imgs input_img_count input_names)
```

**Implementation in header:** [cute_png.h:1909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1909) · [LMX adapter: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2361)

Source: [cute_png.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-163) · [LMX adapter: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2361) · [cute_png.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-165) · [LMX adapter: image.lm2:2361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2361)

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

**Call shape [`cp_depallete_indexed_image`](../image.lm2#L2512):**

```lm2
image\cute_png\cp_depallete_indexed_image(input_img)
```

**Implementation in header:** [cute_png.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1551) · [LMX adapter: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2506)

Source: [cute_png.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-185) · [LMX adapter: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2506) · [cute_png.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-187) · [LMX adapter: image.lm2:2506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2506)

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

**Call shape [`cp_flip_image_horizontal`](../image.lm2#L2489):**

```lm2
image\cute_png\cp_flip_image_horizontal(input_img)
```

**Implementation in header:** [cute_png.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1359) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

Source: [cute_png.h:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-173) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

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

**Call shape [`cp_free_indexed_png`](../image.lm2#L2520):**

```lm2
image\cute_png\cp_free_indexed_png(input_img)
```

**Implementation in header:** [cute_png.h:1544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1544) · [LMX adapter: image.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2516)

Source: [cute_png.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-183) · [LMX adapter: image.lm2:2516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2516)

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

**Call shape [`cp_free_png`](../image.lm2#L2494):**

```lm2
image\cute_png\cp_free_png(input_img)
```

**Implementation in header:** [cute_png.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1352) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

Source: [cute_png.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-172) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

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

**Call shape [`cp_inflate`](../image.lm2#L2469):**

```lm2
image\cute_png\cp_inflate(input_in input_in_bytes input_out input_out_bytes)
```

**Implementation in header:** [cute_png.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-661) · [LMX adapter: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457)

Source: [cute_png.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-141) · [LMX adapter: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457) · [cute_png.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-142) · [LMX adapter: image.lm2:2457](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2457)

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

**Call shape [`cp_load_blank`](../image.lm2#L2356):**

```lm2
image\cute_png\cp_load_blank(input_w input_h)
```

**Implementation in header:** [cute_png.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1332) · [LMX adapter: image.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2349)

Source: [cute_png.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-171) · [LMX adapter: image.lm2:2349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_d6624ab61d095213"></a>
## `cp_load_indexed_png`

loads indexed (paletted) pngs, but does not depalette the image into RGBA pixels these two functions return cp_indexed_image_t::pix as 0 in event of errors call free on cp_indexed_image_t::pix when done, or call cp_free_indexed_png

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png ( const char * file_name )
```

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png`](../image.lm2#L2304):**

```lm2
image\cute_png\cp_load_indexed_png(input_file_name)
```

**Implementation in header:** [cute_png.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1407) · [LMX adapter: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296)

Source: [cute_png.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-178) · [LMX adapter: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296) · [cute_png.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-181) · [LMX adapter: image.lm2:2296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_91c3e3dc9376e220"></a>
## `cp_load_indexed_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const: @` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |

**LMX result type:** `cp_indexed_image_t`.

```c
cp_indexed_image_t cp_load_indexed_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_indexed_image_t`.

**Call shape [`cp_load_indexed_png_mem`](../image.lm2#L2413):**

```lm2
image\cute_png\cp_load_indexed_png_mem(input_png_data input_png_length)
```

**Implementation in header:** [cute_png.h:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1445) · [LMX adapter: image.lm2:2406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2406)

Source: [cute_png.h:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-182) · [LMX adapter: image.lm2:2406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2406)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_c45af86eae44e39f"></a>
## `cp_load_png`

these two functions return cp_image_t::pix as 0 in event of errors call free on cp_image_t::pix when done, or call cp_free_png

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_load_png ( const char * file_name )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png`](../image.lm2#L2292):**

```lm2
image\cute_png\cp_load_png(input_file_name)
```

**Implementation in header:** [cute_png.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1341) · [LMX adapter: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285)

Source: [cute_png.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-167) · [LMX adapter: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285) · [cute_png.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-169) · [LMX adapter: image.lm2:2285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2285)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_45d4b590b141bf91"></a>
## `cp_load_png_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const: @` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_load_png_mem ( const void * png_data , int png_length )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_load_png_mem`](../image.lm2#L2402):**

```lm2
image\cute_png\cp_load_png_mem(input_png_data input_png_length)
```

**Implementation in header:** [cute_png.h:1217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1217) · [LMX adapter: image.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

Source: [cute_png.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-170) · [LMX adapter: image.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2395)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cute_png_alpha.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1f6c5ef8d872f001"></a>
## `cp_load_png_wh`

Reads the w/h of the png without doing any other decompression or parsing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `png_data` | `const: @` | Encoded PNG bytes to decode from memory. † |
| `png_length` | `int` | Number of encoded PNG bytes available in memory. † |
| `w` | `@int` | Receives the PNG image width in pixels. † |
| `h` | `@int` | Receives the PNG image height in pixels. † |

```c
void cp_load_png_wh ( const void * png_data , int png_length , int * w , int * h )
```

**Native result:** `void`.

**Call shape [`cp_load_png_wh`](../image.lm2#L2429):**

```lm2
image\cute_png\cp_load_png_wh(input_png_data input_png_length input_w input_h)
```

**Implementation in header:** [cute_png.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1380) · [LMX adapter: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418)

Source: [cute_png.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-175) · [LMX adapter: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418) · [cute_png.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-176) · [LMX adapter: image.lm2:2418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_51dcaf983d581812"></a>
## `cp_make_atlas`

Constructs an atlas image in-memory. The atlas pixels are stored in the returned image. free the pixels when done with them. The user must provide an array of cp_atlas_image_t for the `imgs` param. `imgs` holds information about uv coordinates for an associated image in the `pngs` array. Output image has NULL pixels buffer in the event of errors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `atlasWidth` | `int` | Requested atlas width in pixels. † |
| `atlasHeight` | `int` | Requested atlas height in pixels. † |
| `pngs` | `const: @cp_image_t` | Array of source pixel images to pack into the atlas. † |
| `png_count` | `int` | Number of source images to pack. † |
| `imgs_out` | `@cp_atlas_image_t` | Destination array receiving each image's placement and texture-coordinate bounds in the atlas. † |

**LMX result type:** `cp_image_t`.

```c
cp_image_t cp_make_atlas ( int atlasWidth , int atlasHeight , const cp_image_t * pngs , int png_count , cp_atlas_image_t * imgs_out )
```

**Native result:** `cp_image_t`.

**Call shape [`cp_make_atlas`](../image.lm2#L2452):**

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
    const: @image\cute_png\cp_image_t: pngs
    int: png_count
    @image\cute_png\cp_atlas_image_t: imgs_out
    return: image\cute_png\cp_image_t
    run:
        return: image\cute_png\cp_make_atlas(atlasWidth atlasHeight pngs png_count imgs_out)
```

Calling `run` yields a `cp_image_t` value that another method of the same input type can receive.

**Implementation in header:** [cute_png.h:1706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1706) · [LMX adapter: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434)

Source: [cute_png.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-157) · [LMX adapter: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434) · [cute_png.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-161) · [LMX adapter: image.lm2:2434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2434)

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

**Call shape [`cp_premultiply`](../image.lm2#L2501):**

```lm2
image\cute_png\cp_premultiply(input_img)
```

**Implementation in header:** [cute_png.h:1654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1654) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

Source: [cute_png.h:189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-189) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485) · [cute_png.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-191) · [LMX adapter: image.lm2:2485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_37079dffbc2f0d45"></a>
## `cp_save_png`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file_name` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `img` | `const: @cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

**LMX result type:** `int`.

```c
int cp_save_png ( const char * file_name , const cp_image_t * img )
```

**Native result:** `int`.

**Call shape [`cp_save_png`](../image.lm2#L2390):**

```lm2
image\cute_png\cp_save_png(input_file_name input_img)
```

**Implementation in header:** [cute_png.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1058) · [LMX adapter: image.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2383)

Source: [cute_png.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-143) · [LMX adapter: image.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)


<a id="method-capi_6e4e61fa1afc35de"></a>
## `cp_save_png_to_memory`

Saves a png file to memory. Call CUTE_PNG_FREE on .data when done.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `img` | `const: @cp_image_t` | Image dimensions and RGBA pixel storage used by the operation. † |

**LMX result type:** `cp_saved_png_t`.

```c
cp_saved_png_t cp_save_png_to_memory ( const cp_image_t * img )
```

**Native result:** `cp_saved_png_t`.

**Call shape [`cp_save_png_to_memory`](../image.lm2#L2480):**

```lm2
image\cute_png\cp_save_png_to_memory(input_img)
```

**Implementation in header:** [cute_png.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-1020) · [LMX adapter: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2474)

Source: [cute_png.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-153) · [LMX adapter: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2474) · [cute_png.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_png.h&lang=en#line-155) · [LMX adapter: image.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-2474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: cute_png](https://github.com/RandyGaul/cute_headers)
