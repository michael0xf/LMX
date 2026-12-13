# graphics:lodepng — method reference

Pinned source version: `7b2893e35891`. License: zlib.

<a id="example"></a>
## LMX example · `lodepng_get_bpp`

Set up RGBA colour mode with 8 bits for each of the four colour and opacity channels.

```lm2
PixelBits:
    const: @image\lodepng\LodePNGColorMode: colorMode
    return: uint
    run:
        return: image\lodepng\lodepng_get_bpp(colorMode)
```

A pixel requires 32 bits, or four bytes before compression.

[`lodepng_get_bpp`](#method-capi_40c443e47b01356f)

## Practical examples

- [Decode a grayscale PNG as RGBA](#scenario-png-gray-to-rgba)
- [Preserve color and transparency in PNG](#scenario-png-rgba-roundtrip)

## Function examples

[`lodepng_chunk_length`](#worked-capi_e2c04f972e478c6c) · [`lodepng_clear_exif`](#worked-capi_8e2df04a927711c7) · [`lodepng_error_text`](#worked-capi_239ae9440e2ecd14) · [`lodepng_huffman_code_lengths`](#worked-capi_2b3eeeea8f4cc6d0)

[`lodepng_is_greyscale_type`](#worked-capi_d1be6f62220fd214)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_26d5e7736706b048"></a>
## `lodepng_add_itext`

push back the 4 texts of 1 chunk at once

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `key` | `const: @char` | Keyword identifying the textual metadata entry. † |
| `langtag` | `const: @char` | Language tag of the international text entry. † |
| `transkey` | `const: @char` | Translated keyword for the international text entry. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_add_itext ( LodePNGInfo * info , const char * key , const char * langtag , const char * transkey , const char * str )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_add_itext`](../image.lm2#L71515):**

```lm2
image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
```

**C implementation in original .cpp:** [lodepng.cpp:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3293)

Source: [lodepng.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:71501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71501) · [lodepng.h:783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:71501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71501)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:783 (lodepng: lodepng_add_itext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-783) · [LMX adapter: image.lm2:71501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71501)


<a id="method-capi_8bb31ea405765036"></a>
## `lodepng_add_text`

push back both texts at once

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `key` | `const: @char` | Keyword identifying the textual metadata entry. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_add_text ( LodePNGInfo * info , const char * key , const char * str )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_add_text`](../image.lm2#L71496):**

```lm2
image\lodepng\lodepng_add_text(input_info input_key input_str)
```

**C implementation in original .cpp:** [lodepng.cpp:3215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3215)

Source: [lodepng.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:71486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71486) · [lodepng.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:71486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:780 (lodepng: lodepng_add_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-780) · [LMX adapter: image.lm2:71486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71486)


<a id="method-capi_c16e3d5f567de123"></a>
## `lodepng_can_have_alpha`

Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_can_have_alpha ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_can_have_alpha`](../image.lm2#L72139):**

```lm2
image\lodepng\lodepng_can_have_alpha(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3079)

Source: [lodepng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-453) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:460 (lodepng: lodepng_can_have_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-460) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_20d0bd0545563b5b"></a>
## `lodepng_chunk_ancillary`

0: it's one of the critical chunk types, 1: it's an ancillary chunk (see PNG standard)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_ancillary ( const unsigned char * chunk )
```

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_ancillary`](../image.lm2#L71270):**

```lm2
image\lodepng\lodepng_chunk_ancillary(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2755)

Source: [lodepng.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1057) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1058 (lodepng: lodepng_chunk_ancillary)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1058) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)


<a id="method-capi_95c30cd6def3ade7"></a>
## `lodepng_chunk_append`

Appends chunk to the data in out. The given chunk should already have its chunk header. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | PNG output buffer extended with the new chunk. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_append ( unsigned char * * out , size_t * outsize , const unsigned char * chunk )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_append`](../image.lm2#L71625):**

```lm2
image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2842)

Source: [lodepng.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1094) · [LMX adapter: image.lm2:71614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71614) · [lodepng.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:71614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71614) · [lodepng.h:1099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:71614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1099 (lodepng: lodepng_chunk_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1099) · [LMX adapter: image.lm2:71614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71614)


<a id="method-capi_857fc7f65c859625"></a>
## `lodepng_chunk_check_crc`

returns 0 if the crc is correct, 1 if it's incorrect (0 for OK as usual!)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_check_crc ( const unsigned char * chunk )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_check_crc`](../image.lm2#L71292):**

```lm2
image\lodepng\lodepng_chunk_check_crc(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2781)

Source: [lodepng.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1070) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286) · [lodepng.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286) · [lodepng.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1071 (lodepng: lodepng_chunk_check_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1071) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286)


<a id="method-capi_4e58c8b740030ae3"></a>
## `lodepng_chunk_create`

Appends new chunk to out. The chunk to append is given by giving its length, type and data separately. The type is a 4-letter string. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | PNG output buffer extended with the new chunk. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `length` | `size_t` | Number of chunk payload bytes. † |
| `type` | `const: @char` | Four-character PNG chunk type identifier. † |
| `data` | `const: @uchar` | Payload bytes of the chunk being created. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_create ( unsigned char * * out , size_t * outsize , size_t length , const char * type , const unsigned char * data )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_create`](../image.lm2#L71786):**

```lm2
image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
```

**C implementation in original .cpp:** [lodepng.cpp:2905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2905)

Source: [lodepng.h:1101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1101) · [LMX adapter: image.lm2:71770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71770) · [lodepng.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:71770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71770) · [lodepng.h:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:71770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1107 (lodepng: lodepng_chunk_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1107) · [LMX adapter: image.lm2:71770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71770)


<a id="method-capi_19309b1e0b661c57"></a>
## `lodepng_chunk_data`

get pointer to the data of the chunk, where the input points to the header of the chunk

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_data ( unsigned char * chunk )
```

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_data`](../image.lm2#L72188):**

```lm2
image\lodepng\lodepng_chunk_data(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2773)

Source: [lodepng.h:1066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1066) · [LMX adapter: image.lm2:72182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72182) · [lodepng.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:72182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72182) · [lodepng.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:72182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72182)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1067 (lodepng: lodepng_chunk_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1067) · [LMX adapter: image.lm2:72182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72182)


<a id="method-capi_3a4f49f323c571e5"></a>
## `lodepng_chunk_data_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_data_const ( const unsigned char * chunk )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_data_const`](../image.lm2#L71249):**

```lm2
image\lodepng\lodepng_chunk_data_const(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2777)

Source: [lodepng.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:71244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71244) · [lodepng.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:71244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71244)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1068 (lodepng: lodepng_chunk_data_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1068) · [LMX adapter: image.lm2:71244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71244)


<a id="method-capi_856195355132512f"></a>
## `lodepng_chunk_find`

Finds the first chunk with the given type in the range [chunk, end), or returns NULL if not found.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |
| `end` | `@uchar` | End of the PNG buffer bounding the chunk scan. † |
| `type` | `const: @[]char` | Four-character PNG chunk type identifier. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_find ( unsigned char * chunk , unsigned char * end , const char type [ 5 ] )
```

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_find`](../image.lm2#L71951):**

```lm2
image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
```

**C implementation in original .cpp:** [lodepng.cpp:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2826)

Source: [lodepng.h:1090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1090) · [LMX adapter: image.lm2:71941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71941) · [lodepng.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:71941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71941) · [lodepng.h:1091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:71941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71941)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1091 (lodepng: lodepng_chunk_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1091) · [LMX adapter: image.lm2:71941](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71941)


<a id="method-capi_837546cb5e998ca2"></a>
## `lodepng_chunk_find_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |
| `end` | `const: @uchar` | End of the PNG buffer bounding the chunk scan. † |
| `type` | `const: @[]char` | Four-character PNG chunk type identifier. † |

**LMX result type:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_find_const ( const unsigned char * chunk , const unsigned char * end , const char type [ 5 ] )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_find_const`](../image.lm2#L71399):**

```lm2
image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
```

**C implementation in original .cpp:** [lodepng.cpp:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2834)

Source: [lodepng.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:71390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71390) · [lodepng.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:71390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71390)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1092 (lodepng: lodepng_chunk_find_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1092) · [LMX adapter: image.lm2:71390](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71390)


<a id="method-capi_b62d3d83e03e107f"></a>
## `lodepng_chunk_generate_crc`

generates the correct CRC from the data and puts it in the last 4 bytes of the chunk

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |

```c
void lodepng_chunk_generate_crc ( unsigned char * chunk )
```

**Native result:** `void`.

**Call shape [`lodepng_chunk_generate_crc`](../image.lm2#L72212):**

```lm2
image\lodepng\lodepng_chunk_generate_crc(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2790)

Source: [lodepng.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1073) · [LMX adapter: image.lm2:72207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207) · [lodepng.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:72207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207) · [lodepng.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:72207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1074 (lodepng: lodepng_chunk_generate_crc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1074) · [LMX adapter: image.lm2:72207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72207)


<a id="method-capi_e2c04f972e478c6c"></a>
## `lodepng_chunk_length`

Gets the length of the data of the chunk. Total chunk length has 12 bytes more. There must be at least 4 bytes to read from. If the result value is too large, it may be corrupt data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_length ( const unsigned char * chunk )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_length`](../image.lm2#L71299):**

```lm2
image\lodepng\lodepng_chunk_length(input_chunk)
```

<a id="worked-capi_e2c04f972e478c6c"></a>
**LMX example · `lodepng_chunk_length`**

Compare the result of `lodepng_chunk_length` with a threshold of 16, including the boundary.

```lm2
uint: measured := image\lodepng\lodepng_chunk_length(chunk)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation in original .cpp:** [lodepng.cpp:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2728)

Source: [lodepng.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1044) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286) · [lodepng.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286) · [lodepng.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1049 (lodepng: lodepng_chunk_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1049) · [LMX adapter: image.lm2:71286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71286)


<a id="method-capi_96866e22aa5c2733"></a>
## `lodepng_chunk_next`

Iterate to next chunks, allows iterating through all chunks of the PNG file.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |
| `end` | `@uchar` | End of the PNG buffer bounding the chunk scan. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_next ( unsigned char * chunk , unsigned char * end )
```

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_next`](../image.lm2#L72203):**

```lm2
image\lodepng\lodepng_chunk_next(input_chunk input_end)
```

<details>
<summary>Details from the library documentation</summary>

Iterate to next chunks, allows iterating through all chunks of the PNG file. Input must be at the beginning of a chunk (result of a previous lodepng_chunk_next call, or the 8th byte of a PNG file which always has the first chunk), or alternatively may point to the first byte of the PNG file (which is not a chunk but the magic header, the function will then skip over it and return the first real chunk). Will output pointer to the start of the next chunk, or at or beyond end of the file if there is no more chunk after this or possibly if the chunk is corrupt. Start this process at the 8th byte of the PNG file. In a non-corrupt PNG file, the last chunk should have name "IEND".

</details>

**C implementation in original .cpp:** [lodepng.cpp:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2796)

Source: [lodepng.h:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1076) · [LMX adapter: image.lm2:72192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192) · [lodepng.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:72192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192) · [lodepng.h:1087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:72192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1087 (lodepng: lodepng_chunk_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1087) · [LMX adapter: image.lm2:72192](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72192)


<a id="method-capi_e0aa9647e31e651e"></a>
## `lodepng_chunk_next_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |
| `end` | `const: @uchar` | End of the PNG buffer bounding the chunk scan. † |

**LMX result type:** `const: @uchar`.

```c
const unsigned char * lodepng_chunk_next_const ( const unsigned char * chunk , const unsigned char * end )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_next_const`](../image.lm2#L71260):**

```lm2
image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
```

**C implementation in original .cpp:** [lodepng.cpp:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2811)

Source: [lodepng.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:71253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71253) · [lodepng.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:71253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71253)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1088 (lodepng: lodepng_chunk_next_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1088) · [LMX adapter: image.lm2:71253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71253)


<a id="method-capi_76cbdbdd9beda4de"></a>
## `lodepng_chunk_private`

0: public, 1: private (see PNG standard)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_private ( const unsigned char * chunk )
```

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_private`](../image.lm2#L71276):**

```lm2
image\lodepng\lodepng_chunk_private(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2759)

Source: [lodepng.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1060) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1061 (lodepng: lodepng_chunk_private)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1061) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)


<a id="method-capi_2ea9e4e2560964af"></a>
## `lodepng_chunk_safetocopy`

0: the chunk is unsafe to copy, 1: the chunk is safe to copy (see PNG standard)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_safetocopy ( const unsigned char * chunk )
```

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_safetocopy`](../image.lm2#L71282):**

```lm2
image\lodepng\lodepng_chunk_safetocopy(input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2769)

Source: [lodepng.h:1063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1063) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264) · [lodepng.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1064 (lodepng: lodepng_chunk_safetocopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1064) · [LMX adapter: image.lm2:71264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71264)


<a id="method-capi_c2c4ffb24c61c247"></a>
## `lodepng_chunk_type`

puts the 4-byte type in null terminated string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `@[]char` | Output storage for the four-character PNG chunk type and its terminator. † |
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |

```c
void lodepng_chunk_type ( char type [ 5 ] , const unsigned char * chunk )
```

**Native result:** `void`.

**Call shape [`lodepng_chunk_type`](../image.lm2#L71324):**

```lm2
image\lodepng\lodepng_chunk_type(input_type input_chunk)
```

**C implementation in original .cpp:** [lodepng.cpp:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2732)

Source: [lodepng.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1051) · [LMX adapter: image.lm2:71317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71317) · [lodepng.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:71317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71317) · [lodepng.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:71317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71317)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1052 (lodepng: lodepng_chunk_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1052) · [LMX adapter: image.lm2:71317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71317)


<a id="method-capi_ebfc725fa75d230c"></a>
## `lodepng_chunk_type_equals`

check if the type is the given type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const: @uchar` | PNG chunk starting at its length field. † |
| `type` | `const: @char` | Four-character PNG chunk type identifier. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_type_equals ( const unsigned char * chunk , const char * type )
```

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_type_equals`](../image.lm2#L71385):**

```lm2
image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
```

**C implementation in original .cpp:** [lodepng.cpp:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2738)

Source: [lodepng.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1054) · [LMX adapter: image.lm2:71377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71377) · [lodepng.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:71377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71377) · [lodepng.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:71377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71377)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1055 (lodepng: lodepng_chunk_type_equals)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1055) · [LMX adapter: image.lm2:71377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71377)


<a id="method-capi_8e2df04a927711c7"></a>
## `lodepng_clear_exif`

use this to clear the exif metadata again after you filled it in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_exif ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_clear_exif`](../image.lm2#L72079):**

```lm2
image\lodepng\lodepng_clear_exif(input_info)
```

<a id="worked-capi_8e2df04a927711c7"></a>
**LMX example · `lodepng_clear_exif`**

Call `lodepng_clear_exif` only after a settings change.

```lm2
if: settingsChanged
    image\lodepng\lodepng_clear_exif(info)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation in original .cpp:** [lodepng.cpp:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3351)

Source: [lodepng.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:793 (lodepng: lodepng_clear_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-793) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_d39ce62e93cd2cf2"></a>
## `lodepng_clear_icc`

use this to clear the profile again after you filled it in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_icc ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_clear_icc`](../image.lm2#L72085):**

```lm2
image\lodepng\lodepng_clear_icc(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3326)

Source: [lodepng.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-789) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-789) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:789 (lodepng: lodepng_clear_icc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-789) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_750251b9d3ca687d"></a>
## `lodepng_clear_itext`

use this to clear the itexts again after you filled them in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_itext ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_clear_itext`](../image.lm2#L72091):**

```lm2
image\lodepng\lodepng_clear_itext(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3263)

Source: [lodepng.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:785 (lodepng: lodepng_clear_itext)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-785) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_a4bb3a5e32ae5d04"></a>
## `lodepng_clear_text`

use this to clear the texts again after you filled them in

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_text ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_clear_text`](../image.lm2#L72097):**

```lm2
image\lodepng\lodepng_clear_text(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3219)

Source: [lodepng.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:781 (lodepng: lodepng_clear_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-781) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_fc57ef08b0f98dba"></a>
## `lodepng_color_mode_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

```c
void lodepng_color_mode_cleanup ( LodePNGColorMode * info )
```

**Native result:** `void`.

**Call shape [`lodepng_color_mode_cleanup`](../image.lm2#L72013):**

```lm2
image\lodepng\lodepng_color_mode_cleanup(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2979)

Source: [lodepng.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009) · [lodepng.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:428 (lodepng: lodepng_color_mode_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-428) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)


<a id="method-capi_18d4416629671d8e"></a>
## `lodepng_color_mode_copy`

return value is error code (0 means no error)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGColorMode` | Destination storage for the operation result. † |
| `source` | `const: @LodePNGColorMode` | Source data used by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_color_mode_copy ( LodePNGColorMode * dest , const LodePNGColorMode * source )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_color_mode_copy`](../image.lm2#L71442):**

```lm2
image\lodepng\lodepng_color_mode_copy(input_dest input_source)
```

**C implementation in original .cpp:** [lodepng.cpp:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2983)

Source: [lodepng.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-429) · [LMX adapter: image.lm2:71434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71434) · [lodepng.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-430) · [LMX adapter: image.lm2:71434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:430 (lodepng: lodepng_color_mode_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-430) · [LMX adapter: image.lm2:71434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71434)


<a id="method-capi_55414170957336cc"></a>
## `lodepng_color_mode_init`

init, cleanup and copy functions to use with this struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

```c
void lodepng_color_mode_init ( LodePNGColorMode * info )
```

**Native result:** `void`.

**Call shape [`lodepng_color_mode_init`](../image.lm2#L72019):**

```lm2
image\lodepng\lodepng_color_mode_init(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2952)

Source: [lodepng.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-426) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009) · [lodepng.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009) · [lodepng.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:427 (lodepng: lodepng_color_mode_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-427) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)


<a id="method-capi_e327dbdff60bc235"></a>
## `lodepng_color_mode_make`

Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `LodePNGColorMode`.

```c
LodePNGColorMode lodepng_color_mode_make ( LodePNGColorType colortype , unsigned bitdepth )
```

**Native result:** `LodePNGColorMode`.

**Call shape [`lodepng_color_mode_make`](../image.lm2#L71312):**

```lm2
image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
```

**C implementation in original .cpp:** [lodepng.cpp:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2994)

Source: [lodepng.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-431) · [LMX adapter: image.lm2:71304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71304) · [lodepng.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:71304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71304) · [lodepng.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:71304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71304)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:432 (lodepng: lodepng_color_mode_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-432) · [LMX adapter: image.lm2:71304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71304)


<a id="method-capi_9d4781193cb53721"></a>
## `lodepng_color_stats_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Image color statistics initialized or accumulated by this operation. † |

```c
void lodepng_color_stats_init ( LodePNGColorStats * stats )
```

**Native result:** `void`.

**Call shape [`lodepng_color_stats_init`](../image.lm2#L72033):**

```lm2
image\lodepng\lodepng_color_stats_init(input_stats)
```

**C implementation in original .cpp:** [lodepng.cpp:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4015)

Source: [lodepng.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:72029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72029) · [lodepng.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:72029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72029)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:897 (lodepng: lodepng_color_stats_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-897) · [LMX adapter: image.lm2:72029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72029)


<a id="method-capi_58558a2265a70e46"></a>
## `lodepng_compress_settings_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@LodePNGCompressSettings` | Settings structure initialized with the library defaults. † |

```c
void lodepng_compress_settings_init ( LodePNGCompressSettings * settings )
```

**Native result:** `void`.

**Call shape [`lodepng_compress_settings_init`](../image.lm2#L72042):**

```lm2
image\lodepng\lodepng_compress_settings_init(input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2319)

Source: [lodepng.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:72038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72038) · [lodepng.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:72038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72038)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:375 (lodepng: lodepng_compress_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-375) · [LMX adapter: image.lm2:72038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72038)


<a id="method-capi_e1ee1c6a5ff07ba3"></a>
## `lodepng_compute_color_stats`

Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Image color statistics initialized or accumulated by this operation. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `mode_in` | `const: @LodePNGColorMode` | Color mode describing the source pixels. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_compute_color_stats ( LodePNGColorStats * stats , const unsigned char * image , unsigned w , unsigned h , const LodePNGColorMode * mode_in )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_compute_color_stats`](../image.lm2#L71481):**

```lm2
image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
```

**C implementation in original .cpp:** [lodepng.cpp:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4050)

Source: [lodepng.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-899) · [LMX adapter: image.lm2:71466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71466) · [lodepng.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:71466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71466) · [lodepng.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:71466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71466)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:901 (lodepng: lodepng_compute_color_stats)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-901) · [LMX adapter: image.lm2:71466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71466)


<a id="method-capi_332d60c1ae3fab47"></a>
## `lodepng_convert`

Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@uchar` | Storage for the result produced by the operation. † |
| `in` | `const: @uchar` | Source pixels in mode_in to convert to mode_out. † |
| `mode_out` | `const: @LodePNGColorMode` | Color mode required for the converted pixels. † |
| `mode_in` | `const: @LodePNGColorMode` | Color mode describing the source pixels. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_convert ( unsigned char * out , const unsigned char * in , const LodePNGColorMode * mode_out , const LodePNGColorMode * mode_in , unsigned w , unsigned h )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_convert`](../image.lm2#L71936):**

```lm2
image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
```

<details>
<summary>Details from the library documentation</summary>

Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

</details>

**C implementation in original .cpp:** [lodepng.cpp:3882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3882)

Source: [lodepng.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-796) · [LMX adapter: image.lm2:71917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71917) · [lodepng.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:71917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71917) · [lodepng.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:71917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71917)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:807 (lodepng: lodepng_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-807) · [LMX adapter: image.lm2:71917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71917)


<a id="method-capi_4cc25f757019495a"></a>
## `lodepng_crc32`

Calculate CRC32 of buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @uchar` | Input bytes included in the CRC-32 calculation. † |
| `len` | `size_t` | Number of input bytes included in the CRC-32 calculation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_crc32 ( const unsigned char * buf , size_t len )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_crc32`](../image.lm2#L71412):**

```lm2
image\lodepng\lodepng_crc32(input_buf input_len)
```

**C implementation in original .cpp:** [lodepng.cpp:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2650)

Source: [lodepng.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1111) · [LMX adapter: image.lm2:71404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71404) · [lodepng.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1112) · [LMX adapter: image.lm2:71404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71404) · [lodepng.h:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1112) · [LMX adapter: image.lm2:71404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71404)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1112 (lodepng: lodepng_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1112) · [LMX adapter: image.lm2:71404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71404)


<a id="method-capi_35d8146afdd8698b"></a>
## `lodepng_decode`

Same as lodepng_decode_memory, but uses a LodePNGState to allow custom settings and getting much more information about the PNG image and color mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode ( unsigned char * * out , unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_decode`](../image.lm2#L71912):**

```lm2
image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
```

**C implementation in original .cpp:** [lodepng.cpp:5532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5532)

Source: [lodepng.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-980) · [LMX adapter: image.lm2:71895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895) · [lodepng.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-984) · [LMX adapter: image.lm2:71895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895) · [example_decode.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-90) · [lodepng.h:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-984) · [LMX adapter: image.lm2:71895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:984 (lodepng: lodepng_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-984) · [LMX adapter: image.lm2:71895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71895)


<a id="method-capi_a3f6bf3e99e19775"></a>
## `lodepng_decode24`

Same as lodepng_decode_memory, but always decodes to 24-bit RGB raw image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode24 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_decode24`](../image.lm2#L71853):**

```lm2
image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
```

**C implementation in original .cpp:** [lodepng.cpp:5598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5598)

Source: [lodepng.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-159) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [lodepng.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-160) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [lodepng.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-160) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:160 (lodepng: lodepng_decode24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-160) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)


<a id="method-capi_4ef60fb082640e25"></a>
## `lodepng_decode24_file`

Same as lodepng_decode_file, but always decodes to 24-bit RGB raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode24_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_decode24_file`](../image.lm2#L71803):**

```lm2
image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5621)

Source: [lodepng.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-181) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [lodepng.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-185) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [lodepng.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-185) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:185 (lodepng: lodepng_decode24_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-185) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)


<a id="method-capi_caf3978dd36bb36a"></a>
## `lodepng_decode32`

Same as lodepng_decode_memory, but always decodes to 32-bit RGBA raw image

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode32 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_decode32`](../image.lm2#L71863):**

```lm2
image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
```

**C implementation in original .cpp:** [lodepng.cpp:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5594)

Source: [lodepng.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-155) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [lodepng.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-156) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839) · [example_decode.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-64) · [lodepng.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-156) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:156 (lodepng: lodepng_decode32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-156) · [LMX adapter: image.lm2:71839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71839)


<a id="method-capi_a957778a973168d6"></a>
## `lodepng_decode32_file`

Same as lodepng_decode_file, but always decodes to 32-bit RGBA raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode32_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_decode32_file`](../image.lm2#L71812):**

```lm2
image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5617)

Source: [lodepng.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-174) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [lodepng.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-178) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791) · [example_decode.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-44) · [lodepng.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-178) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:178 (lodepng: lodepng_decode32_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-178) · [LMX adapter: image.lm2:71791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71791)


<a id="method-capi_0727a498dc88b698"></a>
## `lodepng_decode_file`

Load PNG from disk, from file with given name. Same as the other decode functions, but instead takes a filename as input.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename , LodePNGColorType colortype , unsigned bitdepth )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_decode_file`](../image.lm2#L71834):**

```lm2
image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:5603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5603)

Source: [lodepng.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-164) · [LMX adapter: image.lm2:71817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817) · [lodepng.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-170) · [LMX adapter: image.lm2:71817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817) · [lodepng.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-170) · [LMX adapter: image.lm2:71817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:170 (lodepng: lodepng_decode_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-170) · [LMX adapter: image.lm2:71817](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71817)


<a id="method-capi_61b08626f94e1fb0"></a>
## `lodepng_decode_memory`

Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Output parameter. Pointer to buffer that will contain the raw pixel data. |
| `w` | `@uint` | Output parameter. Pointer to width of pixel data. |
| `h` | `@uint` | Output parameter. Pointer to height of pixel data. |
| `in` | `const: @uchar` | Memory buffer with the PNG file. |
| `insize` | `size_t` | size of the in buffer. |
| `colortype` | `LodePNGColorType` | the desired color type for the raw output image. See explanation on PNG color types. |
| `bitdepth` | `uint` | the desired bit depth for the raw output image. See explanation on PNG color types. |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode_memory ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize , LodePNGColorType colortype , unsigned bitdepth )
```

**Result:** LodePNG error code (0 means no error).

**Call shape [`lodepng_decode_memory`](../image.lm2#L71890):**

```lm2
image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
```

<details>
<summary>Details from the library documentation</summary>

Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out).

Note: for 16-bit per channel colors, uses big endian format like PNG does.

</details>

**C implementation in original .cpp:** [lodepng.cpp:5577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5577)

Source: [lodepng.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-136) · [LMX adapter: image.lm2:71868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868) · [lodepng.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-151) · [LMX adapter: image.lm2:71868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:151 (lodepng: lodepng_decode_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-151) · [LMX adapter: image.lm2:71868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71868)


<a id="method-capi_55d09ab62f1b7a04"></a>
## `lodepng_decoder_settings_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@LodePNGDecoderSettings` | Settings structure initialized with the library defaults. † |

```c
void lodepng_decoder_settings_init ( LodePNGDecoderSettings * settings )
```

**Native result:** `void`.

**Call shape [`lodepng_decoder_settings_init`](../image.lm2#L72051):**

```lm2
image\lodepng\lodepng_decoder_settings_init(input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:5626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5626)

Source: [lodepng.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047) · [lodepng.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:848 (lodepng: lodepng_decoder_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-848) · [LMX adapter: image.lm2:72047](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72047)


<a id="method-capi_a68ef3d835bd314a"></a>
## `lodepng_decompress_settings_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@LodePNGDecompressSettings` | Settings structure initialized with the library defaults. † |

```c
void lodepng_decompress_settings_init ( LodePNGDecompressSettings * settings )
```

**Native result:** `void`.

**Call shape [`lodepng_decompress_settings_init`](../image.lm2#L72060):**

```lm2
image\lodepng\lodepng_decompress_settings_init(input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2340)

Source: [lodepng.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:72056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72056) · [lodepng.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:72056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72056)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:342 (lodepng: lodepng_decompress_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-342) · [LMX adapter: image.lm2:72056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72056)


<a id="method-capi_b7e11434f67873aa"></a>
## `lodepng_deflate`

Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const: @uchar` | Input bytes to compress. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `const: @LodePNGCompressSettings` | Compression options and optional custom compressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_deflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_deflate`](../image.lm2#L71644):**

```lm2
image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2101)

Source: [lodepng.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1159) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630) · [lodepng.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630) · [lodepng.h:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1160 (lodepng: lodepng_deflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1160) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630)


<a id="method-capi_ed4873d25120d1e5"></a>
## `lodepng_encode`

This function allocates the out buffer with standard malloc and stores the size in *outsize.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGState * state )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_encode`](../image.lm2#L71765):**

```lm2
image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
```

**C implementation in original .cpp:** [lodepng.cpp:6510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6510)

Source: [lodepng.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1014) · [LMX adapter: image.lm2:71749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71749) · [lodepng.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:71749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71749) · [example_encode.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=en#line-81) · [lodepng.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:71749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71749)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1015 (lodepng: lodepng_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1015) · [LMX adapter: image.lm2:71749](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71749)


<a id="method-capi_0c064af48e4e2820"></a>
## `lodepng_encode24`

Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode24 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_encode24`](../image.lm2#L71708):**

```lm2
image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
```

**C implementation in original .cpp:** [lodepng.cpp:6881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6881)

Source: [lodepng.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-216) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694) · [lodepng.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694) · [lodepng.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:217 (lodepng: lodepng_encode24)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-217) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694)


<a id="method-capi_408cd4b16bc67690"></a>
## `lodepng_encode24_file`

Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode24_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_encode24_file`](../image.lm2#L71341):**

```lm2
image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6900)

Source: [lodepng.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-240) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329) · [lodepng.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329) · [lodepng.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:244 (lodepng: lodepng_encode24_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-244) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329)


<a id="method-capi_15df76dd4fba9072"></a>
## `lodepng_encode32`

Same as lodepng_encode_memory, but always encodes from 32-bit RGBA raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode32 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_encode32`](../image.lm2#L71718):**

```lm2
image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
```

**C implementation in original .cpp:** [lodepng.cpp:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6877)

Source: [lodepng.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-212) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694) · [lodepng.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694) · [example_encode.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=en#line-58) · [lodepng.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:213 (lodepng: lodepng_encode32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-213) · [LMX adapter: image.lm2:71694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71694)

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
        @uchar: png := 0
        @uchar: restored := 0
        size_t: size := 0
        uint: width := 0
        uint: height := 0
        uint: error := image\lodepng_encode32(@png @size @pixels[0] 2 2)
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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-rgba-roundtrip.lm3&lang=en&ref=main#line-1)


<a id="method-capi_83cc33ae18519da7"></a>
## `lodepng_encode32_file`

Same as lodepng_encode_file, but always encodes from 32-bit RGBA raw image.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode32_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

**Native result:** `unsigned`.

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

**Call shape [`lodepng_encode32_file`](../image.lm2#L71350):**

```lm2
image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:6896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6896)

Source: [lodepng.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-233) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329) · [lodepng.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329) · [example_encode.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=en#line-43) · [lodepng.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:237 (lodepng: lodepng_encode32_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-237) · [LMX adapter: image.lm2:71329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71329)


<a id="method-capi_da57b44af1e26f1d"></a>
## `lodepng_encode_file`

Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const: @uchar` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_encode_file`](../image.lm2#L71372):**

```lm2
image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
```

<details>
<summary>Details from the library documentation</summary>

NOTE: This overwrites existing files without warning!

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

</details>

**C implementation in original .cpp:** [lodepng.cpp:6886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6886)

Source: [lodepng.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-221) · [LMX adapter: image.lm2:71355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71355) · [lodepng.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:71355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71355) · [lodepng.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:71355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71355)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:229 (lodepng: lodepng_encode_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-229) · [LMX adapter: image.lm2:71355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71355)


<a id="method-capi_91bd9cc5e98c4bfb"></a>
## `lodepng_encode_memory`

Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Output parameter. Pointer to buffer that will contain the PNG image data. |
| `outsize` | `@size_t` | Output parameter. Pointer to the size in bytes of the out buffer. |
| `image` | `const: @uchar` | The raw pixel data to encode. The size of this buffer should be |
| `w` | `uint` | width of the raw pixel data in pixels. |
| `h` | `uint` | height of the raw pixel data in pixels. |
| `colortype` | `LodePNGColorType` | the color type of the raw input image. See explanation on PNG color types. |
| `bitdepth` | `uint` | the bit depth of the raw input image. See explanation on PNG color types. |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode_memory ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

**Result:** LodePNG error code (0 means no error).

**Call shape [`lodepng_encode_memory`](../image.lm2#L71744):**

```lm2
image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
```

<details>
<summary>Details from the library documentation</summary>

Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data.

Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

</details>

**C implementation in original .cpp:** [lodepng.cpp:6863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6863)

Source: [lodepng.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-192) · [LMX adapter: image.lm2:71723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71723) · [lodepng.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-208) · [LMX adapter: image.lm2:71723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:208 (lodepng: lodepng_encode_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-208) · [LMX adapter: image.lm2:71723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71723)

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
        @uchar: png := 0
        @uchar: rgba := 0
        size_t: size := 0
        uint: width := 0
        uint: height := 0
        uint: error := image\lodepng_encode_memory(@png @size @gray[0] 4 1 LodepngNative\LCT_GREY() 8)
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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fpng-gray-to-rgba.lm3&lang=en&ref=main#line-1)


<a id="method-capi_088c0b6c09bb3563"></a>
## `lodepng_encoder_settings_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `settings` | `@LodePNGEncoderSettings` | Settings structure initialized with the library defaults. † |

```c
void lodepng_encoder_settings_init ( LodePNGEncoderSettings * settings )
```

**Native result:** `void`.

**Call shape [`lodepng_encoder_settings_init`](../image.lm2#L72069):**

```lm2
image\lodepng\lodepng_encoder_settings_init(input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:6905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6905)

Source: [lodepng.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:72065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72065) · [lodepng.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:72065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72065)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:943 (lodepng: lodepng_encoder_settings_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-943) · [LMX adapter: image.lm2:72065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72065)


<a id="method-capi_239ae9440e2ecd14"></a>
## `lodepng_error_text`

Returns an English description of the numerical error code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `uint` | LodePNG error code to describe. † |

**LMX result type:** `const: @char`.

```c
const char * lodepng_error_text ( unsigned code )
```

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c
  unsigned error;
  unsigned char* image = 0;
  unsigned width, height;

  error = lodepng_decode32_file(&image, &width, &height, filename);
  if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

  /*use image here*/

  free(image);
}

/*
```

Pass input and output filenames as command arguments. Example license — zlib.

**Call shape [`lodepng_error_text`](../image.lm2#L72223):**

```lm2
image\lodepng\lodepng_error_text(input_code)
```

<a id="worked-capi_239ae9440e2ecd14"></a>
**LMX example · `lodepng_error_text`**

Save the address returned by `lodepng_error_text` and check it before accessing the data.

```lm2
const: @char: address := image\lodepng\lodepng_error_text(code)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation in original .cpp:** [lodepng.cpp:6926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6926)

Source: [lodepng.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-307) · [LMX adapter: image.lm2:72217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72217) · [lodepng.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:72217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72217) · [example_decode.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-45) · [lodepng.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:72217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:308 (lodepng: lodepng_error_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-308) · [LMX adapter: image.lm2:72217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72217)


<a id="method-capi_40c443e47b01356f"></a>
## `lodepng_get_bpp`

get the total amount of bits per pixel, based on colortype and bitdepth in the struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_get_bpp ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_get_bpp`](../image.lm2#L72145):**

```lm2
image\lodepng\lodepng_get_bpp(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3051)

Source: [lodepng.h:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-439) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:440 (lodepng: lodepng_get_bpp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-440) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_37cb345e892fbf98"></a>
## `lodepng_get_channels`

get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_get_channels ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_get_channels`](../image.lm2#L72152):**

```lm2
image\lodepng\lodepng_get_channels(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3055)

Source: [lodepng.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-441) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:443 (lodepng: lodepng_get_channels)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-443) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_0038fb10a1c85897"></a>
## `lodepng_get_raw_size`

Returns the byte size of a raw image buffer with given width, height and color mode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `color` | `const: @LodePNGColorMode` | Color mode used to calculate the raw pixel-storage size. † |

**LMX result type:** `size_t`.

```c
size_t lodepng_get_raw_size ( unsigned w , unsigned h , const LodePNGColorMode * color )
```

**Native result:** `size_t`.

**Call shape [`lodepng_get_raw_size`](../image.lm2#L72004):**

```lm2
image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
```

**C implementation in original .cpp:** [lodepng.cpp:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3091)

Source: [lodepng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-461) · [LMX adapter: image.lm2:71994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71994) · [lodepng.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:71994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71994) · [lodepng.h:462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:71994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71994)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:462 (lodepng: lodepng_get_raw_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-462) · [LMX adapter: image.lm2:71994](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71994)


<a id="method-capi_6e0d2b2b7b32df77"></a>
## `lodepng_has_palette_alpha`

only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_has_palette_alpha ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_has_palette_alpha`](../image.lm2#L72159):**

```lm2
image\lodepng\lodepng_has_palette_alpha(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3071)

Source: [lodepng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-450) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:452 (lodepng: lodepng_has_palette_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-452) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_2b3eeeea8f4cc6d0"></a>
## `lodepng_huffman_code_lengths`

Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lengths` | `@uint` | Output array receiving the Huffman code length for each symbol. † |
| `frequencies` | `const: @uint` | Occurrence frequencies of the input symbols. † |
| `numcodes` | `size_t` | Number of symbols and entries in the frequency/length arrays. † |
| `maxbitlen` | `uint` | Maximum permitted Huffman code length in bits. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_huffman_code_lengths ( unsigned * lengths , const unsigned * frequencies , size_t numcodes , unsigned maxbitlen )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_huffman_code_lengths`](../image.lm2#L71969):**

```lm2
image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
```

<a id="worked-capi_2b3eeeea8f4cc6d0"></a>
**LMX example · `lodepng_huffman_code_lengths`**

Find Huffman codes of at most three bits for four symbols with known frequencies. Reserve four entries in `lengths`.

```lm2
size_t: symbols := 4
uint: bitLimit := 3
uint: status := image\lodepng\lodepng_huffman_code_lengths(lengths frequencies symbols bitLimit)
int: ready := status = 0
```

When `ready` is 1, each entry of `lengths` gives the code length for the corresponding symbol. Use these lengths to build the code.

**C implementation in original .cpp:** [lodepng.cpp:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-934)

Source: [lodepng.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1152) · [LMX adapter: image.lm2:71956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71956) · [lodepng.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:71956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71956) · [lodepng.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:71956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71956)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1156 (lodepng: lodepng_huffman_code_lengths)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1156) · [LMX adapter: image.lm2:71956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71956)


<a id="method-capi_68eb03b9f9913253"></a>
## `lodepng_inflate`

Inflate a buffer. Inflate is the decompression step of deflate. Out buffer must be freed after use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `const: @LodePNGDecompressSettings` | Decompression options and optional custom decompressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_inflate`](../image.lm2#L71676):**

```lm2
image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-1399)

Source: [lodepng.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1124) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661) · [lodepng.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1125) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661) · [lodepng.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1125) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1125 (lodepng: lodepng_inflate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1125) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)


<a id="method-capi_ca76d96009c1d12e"></a>
## `lodepng_info_cleanup`

destructs the LodePNGInfo and brings it to invalid state, requiring lodepng_info_init again before reusing it

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_info_cleanup ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_info_cleanup`](../image.lm2#L72103):**

```lm2
image\lodepng\lodepng_info_cleanup(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3404)

Source: [lodepng.h:774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-774) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-775) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-775) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:775 (lodepng: lodepng_info_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-775) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_bac932605d2c4710"></a>
## `lodepng_info_copy`

return value is error code (0 means no error)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGInfo` | Destination storage for the operation result. † |
| `source` | `const: @LodePNGInfo` | Source data used by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_info_copy ( LodePNGInfo * dest , const LodePNGInfo * source )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_info_copy`](../image.lm2#L71560):**

```lm2
image\lodepng\lodepng_info_copy(input_dest input_source)
```

**C implementation in original .cpp:** [lodepng.cpp:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3417)

Source: [lodepng.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-776) · [LMX adapter: image.lm2:71552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71552) · [lodepng.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-777) · [LMX adapter: image.lm2:71552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71552)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:777 (lodepng: lodepng_info_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-777) · [LMX adapter: image.lm2:71552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71552)


<a id="method-capi_ba40e23a73f71ee1"></a>
## `lodepng_info_init`

init, cleanup and copy functions to use with this struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_info_init ( LodePNGInfo * info )
```

**Native result:** `void`.

**Call shape [`lodepng_info_init`](../image.lm2#L72109):**

```lm2
image\lodepng\lodepng_info_init(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3357)

Source: [lodepng.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-772) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-773) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074) · [lodepng.h:773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-773) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:773 (lodepng: lodepng_info_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-773) · [LMX adapter: image.lm2:72074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72074)


<a id="method-capi_3b6e607ec23b22e4"></a>
## `lodepng_inspect`

Read the PNG header, but not the actual data. This returns only the information that is in the IHDR chunk of the PNG, such as width, height and color type. The information is placed in the info_png field of the LodePNGState.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inspect ( unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_inspect`](../image.lm2#L71989):**

```lm2
image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
```

**C implementation in original .cpp:** [lodepng.cpp:4403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4403)

Source: [lodepng.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-988) · [LMX adapter: image.lm2:71974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71974) · [lodepng.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-993) · [LMX adapter: image.lm2:71974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71974) · [lodepng.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-993) · [LMX adapter: image.lm2:71974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71974)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:993 (lodepng: lodepng_inspect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-993) · [LMX adapter: image.lm2:71974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71974)


<a id="method-capi_948828f91e37bfec"></a>
## `lodepng_inspect_chunk`

Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `pos` | `size_t` | Byte offset of the chunk to inspect in the PNG input. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inspect_chunk ( LodePNGState * state , size_t pos , const unsigned char * in , size_t insize )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_inspect_chunk`](../image.lm2#L71592):**

```lm2
image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
```

<details>
<summary>Details from the library documentation</summary>

Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos).

Supports most metadata chunks from the PNG standard (gAMA, bKGD, tEXt, ...). Ignores unsupported, unknown, non-metadata or IHDR chunks (without error). Requirements: &in[pos] must point to start of a chunk, must use regular lodepng_inspect first since format of most other chunks depends on IHDR, and if there is a PLTE chunk, that one must be inspected before tRNS or bKGD.

</details>

**C implementation in original .cpp:** [lodepng.cpp:5252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5252)

Source: [lodepng.h:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-998) · [LMX adapter: image.lm2:71578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71578) · [lodepng.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:71578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71578) · [lodepng.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:71578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71578)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1010 (lodepng: lodepng_inspect_chunk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1010) · [LMX adapter: image.lm2:71578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71578)


<a id="method-capi_30f6ba5737c95875"></a>
## `lodepng_is_alpha_type`

has it got an alpha channel? (only colortype 2 or 6)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_alpha_type ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_is_alpha_type`](../image.lm2#L72165):**

```lm2
image\lodepng\lodepng_is_alpha_type(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3063)

Source: [lodepng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-446) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:447 (lodepng: lodepng_is_alpha_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-447) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_d1be6f62220fd214"></a>
## `lodepng_is_greyscale_type`

is it a grayscale type? (only colortype 0 or 4)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_greyscale_type ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_is_greyscale_type`](../image.lm2#L72171):**

```lm2
image\lodepng\lodepng_is_greyscale_type(input_info)
```

<a id="worked-capi_d1be6f62220fd214"></a>
**LMX example · `lodepng_is_greyscale_type`**

Record the answer from `lodepng_is_greyscale_type` and count true results.

```lm2
int: matches := 0
uint: flag := image\lodepng\lodepng_is_greyscale_type(info)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation in original .cpp:** [lodepng.cpp:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3059)

Source: [lodepng.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-444) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:445 (lodepng: lodepng_is_greyscale_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-445) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_e83b982bac299758"></a>
## `lodepng_is_palette_type`

has it got a palette? (only colortype 3)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `const: @LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_palette_type ( const LodePNGColorMode * info )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_is_palette_type`](../image.lm2#L72177):**

```lm2
image\lodepng\lodepng_is_palette_type(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3067)

Source: [lodepng.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-448) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130) · [lodepng.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:449 (lodepng: lodepng_is_palette_type)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-449) · [LMX adapter: image.lm2:72130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72130)


<a id="method-capi_849b11263f6983ce"></a>
## `lodepng_load_file`

Load a file from disk into buffer. The function allocates the out buffer, and after usage you should free it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | output parameter, contains pointer to loaded buffer. |
| `outsize` | `@size_t` | output parameter, size of the allocated out buffer |
| `filename` | `const: @char` | the path to the file to load |

**LMX result type:** `uint`.

```c
unsigned lodepng_load_file ( unsigned char * * out , size_t * outsize , const char * filename )
```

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

**Call shape [`lodepng_load_file`](../image.lm2#L71609):**

```lm2
image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
```

**C implementation in original .cpp:** [lodepng.cpp:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-377)

Source: [lodepng.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1168) · [LMX adapter: image.lm2:71597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597) · [lodepng.h:1179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1179) · [LMX adapter: image.lm2:71597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597) · [example_decode.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-63)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1179 (lodepng: lodepng_load_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1179) · [LMX adapter: image.lm2:71597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71597)


<a id="method-capi_88412c455afefd04"></a>
## `lodepng_palette_add`

add 1 color to the palette

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |
| `r` | `uchar` | Red component of the palette entry. † |
| `g` | `uchar` | Green component of the palette entry. † |
| `b` | `uchar` | Blue component of the palette entry. † |
| `a` | `uchar` | Alpha component of the palette entry. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_palette_add ( LodePNGColorMode * info , unsigned char r , unsigned char g , unsigned char b , unsigned char a )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_palette_add`](../image.lm2#L71461):**

```lm2
image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
```

**C implementation in original .cpp:** [lodepng.cpp:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3033)

Source: [lodepng.h:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-435) · [LMX adapter: image.lm2:71447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71447) · [lodepng.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:71447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71447) · [lodepng.h:436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:71447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:436 (lodepng: lodepng_palette_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-436) · [LMX adapter: image.lm2:71447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71447)


<a id="method-capi_ac0d0dc6a5142870"></a>
## `lodepng_palette_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

```c
void lodepng_palette_clear ( LodePNGColorMode * info )
```

**Native result:** `void`.

**Call shape [`lodepng_palette_clear`](../image.lm2#L72024):**

```lm2
image\lodepng\lodepng_palette_clear(input_info)
```

**C implementation in original .cpp:** [lodepng.cpp:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3027)

Source: [lodepng.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009) · [lodepng.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:434 (lodepng: lodepng_palette_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-434) · [LMX adapter: image.lm2:72009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72009)


<a id="method-capi_cb9fea4228524dbd"></a>
## `lodepng_save_file`

Save a file from buffer to disk. Warning, if it exists, this function overwrites the file without warning!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @uchar` | the buffer to write |
| `buffersize` | `size_t` | size of the buffer to write |
| `filename` | `const: @char` | the path to the file to save to |

**LMX result type:** `uint`.

```c
unsigned lodepng_save_file ( const unsigned char * buffer , size_t buffersize , const char * filename )
```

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

**Call shape [`lodepng_save_file`](../image.lm2#L71429):**

```lm2
image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
```

**C implementation in original .cpp:** [lodepng.cpp:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-387)

Source: [lodepng.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1181) · [LMX adapter: image.lm2:71417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71417) · [lodepng.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1192) · [LMX adapter: image.lm2:71417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71417) · [example_encode.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_encode.c&lang=en#line-59)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1192 (lodepng: lodepng_save_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1192) · [LMX adapter: image.lm2:71417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71417)


<a id="method-capi_a0534406bb2d535b"></a>
## `lodepng_set_exif`

replaces if exists

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `exif` | `const: @uchar` | Exif metadata bytes to store in the PNG information structure. † |
| `exif_size` | `uint` | Length or extent of the data referenced by `exif`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_set_exif ( LodePNGInfo * info , const unsigned char * exif , unsigned exif_size )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_set_exif`](../image.lm2#L71547):**

```lm2
image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
```

**C implementation in original .cpp:** [lodepng.cpp:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3332)

Source: [lodepng.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-791) · [LMX adapter: image.lm2:71537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71537) · [lodepng.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:71537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71537) · [lodepng.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:71537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71537)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:792 (lodepng: lodepng_set_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-792) · [LMX adapter: image.lm2:71537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71537)


<a id="method-capi_a2bd5d6cc416f4a3"></a>
## `lodepng_set_icc`

replaces if exists

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `name` | `const: @char` | Name identifying the embedded ICC color profile. † |
| `profile` | `const: @uchar` | Bytes of the ICC color profile to store. † |
| `profile_size` | `uint` | Length or extent of the data referenced by `profile`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_set_icc ( LodePNGInfo * info , const char * name , const unsigned char * profile , unsigned profile_size )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_set_icc`](../image.lm2#L71532):**

```lm2
image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
```

**C implementation in original .cpp:** [lodepng.cpp:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3298)

Source: [lodepng.h:787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-787) · [LMX adapter: image.lm2:71520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71520) · [lodepng.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-788) · [LMX adapter: image.lm2:71520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71520) · [lodepng.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-788) · [LMX adapter: image.lm2:71520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:788 (lodepng: lodepng_set_icc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-788) · [LMX adapter: image.lm2:71520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71520)


<a id="method-capi_6d79e94d0697cc07"></a>
## `lodepng_state_cleanup`

destructs the LodePNGState and brings it to invalid state, requiring lodepng_info_init again before reusing it

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

```c
void lodepng_state_cleanup ( LodePNGState * state )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
  free(png);

  /*use image here*/
  /*state contains extra information about the PNG such as text chunks, ...*/

  lodepng_state_cleanup(&state);
  free(image);
}

int main(int argc, char *argv[]) {
  const char* filename = argc > 1 ? argv[1] : "test.png";

  decodeOneStep(filename);
```

Pass input and output filenames as command arguments. Example license — zlib.

**Call shape [`lodepng_state_cleanup`](../image.lm2#L72119):**

```lm2
image\lodepng\lodepng_state_cleanup(input_state)
```

**C implementation in original .cpp:** [lodepng.cpp:5656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5656)

Source: [lodepng.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-973) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114) · [lodepng.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-974) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114) · [example_decode.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-98)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:974 (lodepng: lodepng_state_cleanup)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-974) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114)


<a id="method-capi_75c730d77e3b3d6b"></a>
## `lodepng_state_copy`

return value is error code (0 means no error)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `source` | `const: @LodePNGState` | PNG codec state combining settings and image metadata. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_state_copy ( LodePNGState * dest , const LodePNGState * source )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_state_copy`](../image.lm2#L71573):**

```lm2
image\lodepng\lodepng_state_copy(input_dest input_source)
```

**C implementation in original .cpp:** [lodepng.cpp:5661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5661)

Source: [lodepng.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-975) · [LMX adapter: image.lm2:71565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71565) · [lodepng.h:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-976) · [LMX adapter: image.lm2:71565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71565)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:976 (lodepng: lodepng_state_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-976) · [LMX adapter: image.lm2:71565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71565)


<a id="method-capi_30e20f4112017807"></a>
## `lodepng_state_init`

init, cleanup and copy functions to use with this struct

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

```c
void lodepng_state_init ( LodePNGState * state )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
unsigned width, height;
unsigned char* png = 0;
size_t pngsize;
LodePNGState state;

lodepng_state_init(&state);
/*optionally customize the state*/

error = lodepng_load_file(&png, &pngsize, filename);
if(!error) error = lodepng_decode(&image, &width, &height, &state, png, pngsize);
if(error) printf("error %u: %s\n", error, lodepng_error_text(error));

free(png);
```

Pass input and output filenames as command arguments. Example license — zlib.

**Call shape [`lodepng_state_init`](../image.lm2#L72125):**

```lm2
image\lodepng\lodepng_state_init(input_state)
```

**C implementation in original .cpp:** [lodepng.cpp:5644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5644)

Source: [lodepng.h:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-971) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114) · [lodepng.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-972) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114) · [example_decode.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flodepng%2Fexamples%2Fexample_decode.c&lang=en#line-86)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:972 (lodepng: lodepng_state_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-972) · [LMX adapter: image.lm2:72114](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72114)


<a id="method-capi_1deed667362136f4"></a>
## `lodepng_zlib_compress`

Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const: @uchar` | Input bytes to compress. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `const: @LodePNGCompressSettings` | Compression options and optional custom compressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_zlib_compress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_zlib_compress`](../image.lm2#L71656):**

```lm2
image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2241)

Source: [lodepng.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1141) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630) · [lodepng.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630) · [lodepng.h:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1148 (lodepng: lodepng_zlib_compress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1148) · [LMX adapter: image.lm2:71630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71630)


<a id="method-capi_f23d619238289cc6"></a>
## `lodepng_zlib_decompress`

Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const: @uchar` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `const: @LodePNGDecompressSettings` | Decompression options and optional custom decompressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_zlib_decompress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

**Native result:** `unsigned`.

**Call shape [`lodepng_zlib_decompress`](../image.lm2#L71689):**

```lm2
image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
```

**C implementation in original .cpp:** [lodepng.cpp:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2202)

Source: [lodepng.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1129) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661) · [lodepng.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661) · [lodepng.h:1135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: lodepng.h:1135 (lodepng: lodepng_zlib_decompress)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.h&lang=en#line-1135) · [LMX adapter: image.lm2:71661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-71661)
