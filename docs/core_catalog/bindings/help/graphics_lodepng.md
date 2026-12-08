# graphics:lodepng — method reference

Pinned source version: `7b2893e35891`. License: zlib.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_26d5e7736706b048"></a>
## `lodepng_add_itext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `key` | `const_char_ptr` | Keyword identifying the textual metadata entry. † |
| `langtag` | `const_char_ptr` | Language tag of the international text entry. † |
| `transkey` | `const_char_ptr` | Translated keyword for the international text entry. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_add_itext ( LodePNGInfo * info , const char * key , const char * langtag , const char * transkey , const char * str )
```

push back the 4 texts of 1 chunk at once

**Native result:** `unsigned`.

**Call shape [`lodepng_add_itext`](../image.lm2#L72197):**

```lm2
image\lodepng\lodepng_add_itext(input_info input_key input_langtag input_transkey input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3293)

Source: [lodepng.h:783](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783) · [lodepng.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L783)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_add_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L783)


<a id="method-capi_8bb31ea405765036"></a>
## `lodepng_add_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `key` | `const_char_ptr` | Keyword identifying the textual metadata entry. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_add_text ( LodePNGInfo * info , const char * key , const char * str )
```

push back both texts at once

**Native result:** `unsigned`.

**Call shape [`lodepng_add_text`](../image.lm2#L72178):**

```lm2
image\lodepng\lodepng_add_text(input_info input_key input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3215)

Source: [lodepng.h:780](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780) · [lodepng.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L780)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_add_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L780)


<a id="method-capi_c16e3d5f567de123"></a>
## `lodepng_can_have_alpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_can_have_alpha ( const LodePNGColorMode * info )
```

Check if the given color info indicates the possibility of having non-opaque pixels in the PNG image. Returns true if the image can have translucent or invisible pixels (it still be opaque if it doesn't use such pixels). Returns false if the image can only have opaque pixels. In detail, it returns true only if it's a color type with alpha, or has a palette with non-opaque values, or if "key_defined" is true.

**Native result:** `unsigned`.

**Call shape [`lodepng_can_have_alpha`](../image.lm2#L72819):**

```lm2
image\lodepng\lodepng_can_have_alpha(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3079)

Source: [lodepng.h:453](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L453) · [lodepng.h:460](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460) · [lodepng.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_can_have_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L460)


<a id="method-capi_20d0bd0545563b5b"></a>
## `lodepng_chunk_ancillary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_ancillary ( const unsigned char * chunk )
```

0: it's one of the critical chunk types, 1: it's an ancillary chunk (see PNG standard)

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_ancillary`](../image.lm2#L71952):**

```lm2
image\lodepng\lodepng_chunk_ancillary(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2755)

Source: [lodepng.h:1057](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1057) · [lodepng.h:1058](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058) · [lodepng.h:1058](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1058)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_ancillary](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1058)


<a id="method-capi_95c30cd6def3ade7"></a>
## `lodepng_chunk_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | PNG output buffer extended with the new chunk. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_append ( unsigned char * * out , size_t * outsize , const unsigned char * chunk )
```

Appends chunk to the data in out. The given chunk should already have its chunk header. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_append`](../image.lm2#L72307):**

```lm2
image\lodepng\lodepng_chunk_append(input_out input_outsize input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2842)

Source: [lodepng.h:1094](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1094) · [lodepng.h:1099](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099) · [lodepng.h:1099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1099)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_append](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1099)


<a id="method-capi_857fc7f65c859625"></a>
## `lodepng_chunk_check_crc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_check_crc ( const unsigned char * chunk )
```

returns 0 if the crc is correct, 1 if it's incorrect (0 for OK as usual!)

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_check_crc`](../image.lm2#L71974):**

```lm2
image\lodepng\lodepng_chunk_check_crc(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2781)

Source: [lodepng.h:1070](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1070) · [lodepng.h:1071](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071) · [lodepng.h:1071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1071)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_check_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1071)


<a id="method-capi_4e58c8b740030ae3"></a>
## `lodepng_chunk_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | PNG output buffer extended with the new chunk. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `length` | `size_t` | Number of chunk payload bytes. † |
| `type` | `const_char_ptr` | Four-character PNG chunk type identifier. † |
| `data` | `const_uchar_ptr` | Payload bytes of the chunk being created. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_create ( unsigned char * * out , size_t * outsize , size_t length , const char * type , const unsigned char * data )
```

Appends new chunk to out. The chunk to append is given by giving its length, type and data separately. The type is a 4-letter string. The out variable and outsize are updated to reflect the new reallocated buffer. Returns error code (0 if it went ok)

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_create`](../image.lm2#L72466):**

```lm2
image\lodepng\lodepng_chunk_create(input_out input_outsize input_length input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2905)

Source: [lodepng.h:1101](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1101) · [lodepng.h:1107](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107) · [lodepng.h:1107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_create](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1107)


<a id="method-capi_19309b1e0b661c57"></a>
## `lodepng_chunk_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_data ( unsigned char * chunk )
```

get pointer to the data of the chunk, where the input points to the header of the chunk

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_data`](../image.lm2#L72868):**

```lm2
image\lodepng\lodepng_chunk_data(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2773)

Source: [lodepng.h:1066](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1066) · [lodepng.h:1067](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067) · [lodepng.h:1067](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1067)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_data](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1067)


<a id="method-capi_3a4f49f323c571e5"></a>
## `lodepng_chunk_data_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_data_const ( const unsigned char * chunk )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_data_const`](../image.lm2#L71931):**

```lm2
image\lodepng\lodepng_chunk_data_const(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2777)

Source: [lodepng.h:1068](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068) · [lodepng.h:1068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_data_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1068)


<a id="method-capi_856195355132512f"></a>
## `lodepng_chunk_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |
| `end` | `@uchar` | End of the PNG buffer bounding the chunk scan. † |
| `type` | `const_char_array_5_parameter` | Four-character PNG chunk type identifier. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_find ( unsigned char * chunk , unsigned char * end , const char type [ 5 ] )
```

Finds the first chunk with the given type in the range [chunk, end), or returns NULL if not found.

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_find`](../image.lm2#L72631):**

```lm2
image\lodepng\lodepng_chunk_find(input_chunk input_end input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2826)

Source: [lodepng.h:1090](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1090) · [lodepng.h:1091](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091) · [lodepng.h:1091](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1091)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_find](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1091)


<a id="method-capi_837546cb5e998ca2"></a>
## `lodepng_chunk_find_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |
| `end` | `const_uchar_ptr` | End of the PNG buffer bounding the chunk scan. † |
| `type` | `const_char_array_5_parameter` | Four-character PNG chunk type identifier. † |

**LMX result type:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_find_const ( const unsigned char * chunk , const unsigned char * end , const char type [ 5 ] )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_find_const`](../image.lm2#L72081):**

```lm2
image\lodepng\lodepng_chunk_find_const(input_chunk input_end input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2834)

Source: [lodepng.h:1092](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092) · [lodepng.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1092)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_find_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1092)


<a id="method-capi_b62d3d83e03e107f"></a>
## `lodepng_chunk_generate_crc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |

```c
void lodepng_chunk_generate_crc ( unsigned char * chunk )
```

generates the correct CRC from the data and puts it in the last 4 bytes of the chunk

**Native result:** `void`.

**Call shape [`lodepng_chunk_generate_crc`](../image.lm2#L72892):**

```lm2
image\lodepng\lodepng_chunk_generate_crc(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2790)

Source: [lodepng.h:1073](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1073) · [lodepng.h:1074](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074) · [lodepng.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1074)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_generate_crc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1074)


<a id="method-capi_e2c04f972e478c6c"></a>
## `lodepng_chunk_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_chunk_length ( const unsigned char * chunk )
```

Gets the length of the data of the chunk. Total chunk length has 12 bytes more. There must be at least 4 bytes to read from. If the result value is too large, it may be corrupt data.

**Native result:** `unsigned`.

**Call shape [`lodepng_chunk_length`](../image.lm2#L71981):**

```lm2
image\lodepng\lodepng_chunk_length(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2728)

Source: [lodepng.h:1044](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1044) · [lodepng.h:1049](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049) · [lodepng.h:1049](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1049)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_length](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1049)


<a id="method-capi_96866e22aa5c2733"></a>
## `lodepng_chunk_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `@uchar` | PNG chunk starting at its length field. † |
| `end` | `@uchar` | End of the PNG buffer bounding the chunk scan. † |

**LMX result type:** `@uchar`.

```c
unsigned char * lodepng_chunk_next ( unsigned char * chunk , unsigned char * end )
```

Iterate to next chunks, allows iterating through all chunks of the PNG file. Input must be at the beginning of a chunk (result of a previous lodepng_chunk_next call, or the 8th byte of a PNG file which always has the first chunk), or alternatively may point to the first byte of the PNG file (which is not a chunk but the magic header, the function will then skip over it and return the first real chunk). Will output pointer to the start of the next chunk, or at or beyond end of the file if there is no more chunk after this or possibly if the chunk is corrupt. Start this process at the 8th byte of the PNG file. In a non-corrupt PNG file, the last chunk should have name "IEND".

**Native result:** `unsigned char *`.

**Call shape [`lodepng_chunk_next`](../image.lm2#L72883):**

```lm2
image\lodepng\lodepng_chunk_next(input_chunk input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2796)

Source: [lodepng.h:1076](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1076) · [lodepng.h:1087](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087) · [lodepng.h:1087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1087)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_next](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1087)


<a id="method-capi_e0aa9647e31e651e"></a>
## `lodepng_chunk_next_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |
| `end` | `const_uchar_ptr` | End of the PNG buffer bounding the chunk scan. † |

**LMX result type:** `const_uchar_ptr`.

```c
const unsigned char * lodepng_chunk_next_const ( const unsigned char * chunk , const unsigned char * end )
```

**Native result:** `const unsigned char *`.

**Call shape [`lodepng_chunk_next_const`](../image.lm2#L71942):**

```lm2
image\lodepng\lodepng_chunk_next_const(input_chunk input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2811)

Source: [lodepng.h:1088](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088) · [lodepng.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1088)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_next_const](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1088)


<a id="method-capi_76cbdbdd9beda4de"></a>
## `lodepng_chunk_private`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_private ( const unsigned char * chunk )
```

0: public, 1: private (see PNG standard)

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_private`](../image.lm2#L71958):**

```lm2
image\lodepng\lodepng_chunk_private(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2759)

Source: [lodepng.h:1060](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1060) · [lodepng.h:1061](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061) · [lodepng.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1061)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_private](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1061)


<a id="method-capi_2ea9e4e2560964af"></a>
## `lodepng_chunk_safetocopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_safetocopy ( const unsigned char * chunk )
```

0: the chunk is unsafe to copy, 1: the chunk is safe to copy (see PNG standard)

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_safetocopy`](../image.lm2#L71964):**

```lm2
image\lodepng\lodepng_chunk_safetocopy(input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2769)

Source: [lodepng.h:1063](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1063) · [lodepng.h:1064](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064) · [lodepng.h:1064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1064)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_safetocopy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1064)


<a id="method-capi_c2c4ffb24c61c247"></a>
## `lodepng_chunk_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `char_array_5_parameter` | Output storage for the four-character PNG chunk type and its terminator. † |
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |

```c
void lodepng_chunk_type ( char type [ 5 ] , const unsigned char * chunk )
```

puts the 4-byte type in null terminated string

**Native result:** `void`.

**Call shape [`lodepng_chunk_type`](../image.lm2#L72006):**

```lm2
image\lodepng\lodepng_chunk_type(input_type input_chunk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2732)

Source: [lodepng.h:1051](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1051) · [lodepng.h:1052](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052) · [lodepng.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1052)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1052)


<a id="method-capi_ebfc725fa75d230c"></a>
## `lodepng_chunk_type_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `chunk` | `const_uchar_ptr` | PNG chunk starting at its length field. † |
| `type` | `const_char_ptr` | Four-character PNG chunk type identifier. † |

**LMX result type:** `uchar`.

```c
unsigned char lodepng_chunk_type_equals ( const unsigned char * chunk , const char * type )
```

check if the type is the given type

**Native result:** `unsigned char`.

**Call shape [`lodepng_chunk_type_equals`](../image.lm2#L72067):**

```lm2
image\lodepng\lodepng_chunk_type_equals(input_chunk input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2738)

Source: [lodepng.h:1054](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1054) · [lodepng.h:1055](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055) · [lodepng.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1055)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_chunk_type_equals](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1055)


<a id="method-capi_8e2df04a927711c7"></a>
## `lodepng_clear_exif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_exif ( LodePNGInfo * info )
```

use this to clear the exif metadata again after you filled it in

**Native result:** `void`.

**Call shape [`lodepng_clear_exif`](../image.lm2#L72759):**

```lm2
image\lodepng\lodepng_clear_exif(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3351)

Source: [lodepng.h:793](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793) · [lodepng.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L793)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L793)


<a id="method-capi_d39ce62e93cd2cf2"></a>
## `lodepng_clear_icc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_icc ( LodePNGInfo * info )
```

use this to clear the profile again after you filled it in

**Native result:** `void`.

**Call shape [`lodepng_clear_icc`](../image.lm2#L72765):**

```lm2
image\lodepng\lodepng_clear_icc(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3326)

Source: [lodepng.h:789](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789) · [lodepng.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L789)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L789)


<a id="method-capi_750251b9d3ca687d"></a>
## `lodepng_clear_itext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_itext ( LodePNGInfo * info )
```

use this to clear the itexts again after you filled them in

**Native result:** `void`.

**Call shape [`lodepng_clear_itext`](../image.lm2#L72771):**

```lm2
image\lodepng\lodepng_clear_itext(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3263)

Source: [lodepng.h:785](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785) · [lodepng.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L785)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_itext](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L785)


<a id="method-capi_a4bb3a5e32ae5d04"></a>
## `lodepng_clear_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_clear_text ( LodePNGInfo * info )
```

use this to clear the texts again after you filled them in

**Native result:** `void`.

**Call shape [`lodepng_clear_text`](../image.lm2#L72777):**

```lm2
image\lodepng\lodepng_clear_text(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3219)

Source: [lodepng.h:781](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781) · [lodepng.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L781)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_clear_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L781)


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

**Call shape [`lodepng_color_mode_cleanup`](../image.lm2#L72693):**

```lm2
image\lodepng\lodepng_color_mode_cleanup(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2979)

Source: [lodepng.h:428](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428) · [lodepng.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L428)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L428)


<a id="method-capi_18d4416629671d8e"></a>
## `lodepng_color_mode_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGColorMode` | Destination storage for the operation result. † |
| `source` | `@const_LodePNGColorMode` | Source data used by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_color_mode_copy ( LodePNGColorMode * dest , const LodePNGColorMode * source )
```

return value is error code (0 means no error)

**Native result:** `unsigned`.

**Call shape [`lodepng_color_mode_copy`](../image.lm2#L72124):**

```lm2
image\lodepng\lodepng_color_mode_copy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2983)

Source: [lodepng.h:429](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L429) · [lodepng.h:430](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L430)


<a id="method-capi_55414170957336cc"></a>
## `lodepng_color_mode_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

```c
void lodepng_color_mode_init ( LodePNGColorMode * info )
```

init, cleanup and copy functions to use with this struct

**Native result:** `void`.

**Call shape [`lodepng_color_mode_init`](../image.lm2#L72699):**

```lm2
image\lodepng\lodepng_color_mode_init(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2952)

Source: [lodepng.h:426](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L426) · [lodepng.h:427](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427) · [lodepng.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L427)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L427)


<a id="method-capi_e327dbdff60bc235"></a>
## `lodepng_color_mode_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `LodePNGColorMode`.

```c
LodePNGColorMode lodepng_color_mode_make ( LodePNGColorType colortype , unsigned bitdepth )
```

Makes a temporary LodePNGColorMode that does not need cleanup (no palette)

**Native result:** `LodePNGColorMode`.

**Call shape [`lodepng_color_mode_make`](../image.lm2#L71994):**

```lm2
image\lodepng\lodepng_color_mode_make(input_colortype input_bitdepth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2994)

Source: [lodepng.h:431](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L431) · [lodepng.h:432](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432) · [lodepng.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_mode_make](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L432)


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

**Call shape [`lodepng_color_stats_init`](../image.lm2#L72713):**

```lm2
image\lodepng\lodepng_color_stats_init(input_stats)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:4015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4015)

Source: [lodepng.h:897](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897) · [lodepng.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L897)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_color_stats_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L897)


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

**Call shape [`lodepng_compress_settings_init`](../image.lm2#L72722):**

```lm2
image\lodepng\lodepng_compress_settings_init(input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2319)

Source: [lodepng.h:375](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375) · [lodepng.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L375)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_compress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L375)


<a id="method-capi_e1ee1c6a5ff07ba3"></a>
## `lodepng_compute_color_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stats` | `@LodePNGColorStats` | Image color statistics initialized or accumulated by this operation. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `mode_in` | `@const_LodePNGColorMode` | Color mode describing the source pixels. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_compute_color_stats ( LodePNGColorStats * stats , const unsigned char * image , unsigned w , unsigned h , const LodePNGColorMode * mode_in )
```

Get a LodePNGColorStats of the image. The stats must already have been inited. Returns error code (e.g. alloc fail) or 0 if ok.

**Native result:** `unsigned`.

**Call shape [`lodepng_compute_color_stats`](../image.lm2#L72163):**

```lm2
image\lodepng\lodepng_compute_color_stats(input_stats input_image input_w input_h input_mode_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4050)

Source: [lodepng.h:899](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L899) · [lodepng.h:901](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901) · [lodepng.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L901)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_compute_color_stats](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L901)


<a id="method-capi_332d60c1ae3fab47"></a>
## `lodepng_convert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@uchar` | Storage for the result produced by the operation. † |
| `in` | `const_uchar_ptr` | Source pixels in mode_in to convert to mode_out. † |
| `mode_out` | `@const_LodePNGColorMode` | Color mode required for the converted pixels. † |
| `mode_in` | `@const_LodePNGColorMode` | Color mode describing the source pixels. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_convert ( unsigned char * out , const unsigned char * in , const LodePNGColorMode * mode_out , const LodePNGColorMode * mode_in , unsigned w , unsigned h )
```

Converts raw buffer from one color type to another color type, based on LodePNGColorMode structs to describe the input and output color type. See the reference manual at the end of this header file to see which color conversions are supported. return value = LodePNG error code (0 if all went ok, an error if the conversion isn't supported) The out buffer must have size (w * h * bpp + 7) / 8, where bpp is the bits per pixel of the output color type (lodepng_get_bpp). For < 8 bpp images, there should not be padding bits at the end of scanlines. For 16-bit per channel colors, uses big endian format like PNG does. Return value is LodePNG error code

**Native result:** `unsigned`.

**Call shape [`lodepng_convert`](../image.lm2#L72616):**

```lm2
image\lodepng\lodepng_convert(input_out input_in input_mode_out input_mode_in input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3882)

Source: [lodepng.h:796](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L796) · [lodepng.h:807](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807) · [lodepng.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L807)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_convert](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L807)


<a id="method-capi_4cc25f757019495a"></a>
## `lodepng_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_uchar_ptr` | Input bytes included in the CRC-32 calculation. † |
| `len` | `size_t` | Number of input bytes included in the CRC-32 calculation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_crc32 ( const unsigned char * buf , size_t len )
```

Calculate CRC32 of buffer

**Native result:** `unsigned`.

**Call shape [`lodepng_crc32`](../image.lm2#L72094):**

```lm2
image\lodepng\lodepng_crc32(input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2650)

Source: [lodepng.h:1111](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1111) · [lodepng.h:1112](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112) · [lodepng.h:1112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1112)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_crc32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1112)


<a id="method-capi_35d8146afdd8698b"></a>
## `lodepng_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode ( unsigned char * * out , unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

Same as lodepng_decode_memory, but uses a LodePNGState to allow custom settings and getting much more information about the PNG image and color mode.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_decode`](../image.lm2#L72592):**

```lm2
image\lodepng\lodepng_decode(input_out input_w input_h input_state input_in input_insize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5532)

Source: [lodepng.h:980](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L980) · [lodepng.h:984](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984) · [example_decode.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L90) · [lodepng.h:984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L984)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L984)


<a id="method-capi_a3f6bf3e99e19775"></a>
## `lodepng_decode24`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode24 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

Same as lodepng_decode_memory, but always decodes to 24-bit RGB raw image

**Native result:** `unsigned`.

**Call shape [`lodepng_decode24`](../image.lm2#L72533):**

```lm2
image\lodepng\lodepng_decode24(input_out input_w input_h input_in input_insize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5598)

Source: [lodepng.h:159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L159) · [lodepng.h:160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160) · [lodepng.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode24](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L160)


<a id="method-capi_4ef60fb082640e25"></a>
## `lodepng_decode24_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode24_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

Same as lodepng_decode_file, but always decodes to 24-bit RGB raw image.

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

**Native result:** `unsigned`.

**Call shape [`lodepng_decode24_file`](../image.lm2#L72483):**

```lm2
image\lodepng\lodepng_decode24_file(input_out input_w input_h input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5621)

Source: [lodepng.h:181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L181) · [lodepng.h:185](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185) · [lodepng.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L185)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode24_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L185)


<a id="method-capi_caf3978dd36bb36a"></a>
## `lodepng_decode32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode32 ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize )
```

Same as lodepng_decode_memory, but always decodes to 32-bit RGBA raw image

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_decode32`](../image.lm2#L72543):**

```lm2
image\lodepng\lodepng_decode32(input_out input_w input_h input_in input_insize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5594)

Source: [lodepng.h:155](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L155) · [lodepng.h:156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156) · [example_decode.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L64) · [lodepng.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L156)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L156)


<a id="method-capi_a957778a973168d6"></a>
## `lodepng_decode32_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode32_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename )
```

Same as lodepng_decode_file, but always decodes to 32-bit RGBA raw image.

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_decode32_file`](../image.lm2#L72492):**

```lm2
image\lodepng\lodepng_decode32_file(input_out input_w input_h input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5617)

Source: [lodepng.h:174](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L174) · [lodepng.h:178](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178) · [example_decode.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L44) · [lodepng.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L178)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode32_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L178)


<a id="method-capi_0727a498dc88b698"></a>
## `lodepng_decode_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode_file ( unsigned char * * out , unsigned * w , unsigned * h , const char * filename , LodePNGColorType colortype , unsigned bitdepth )
```

Load PNG from disk, from file with given name. Same as the other decode functions, but instead takes a filename as input.

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and decode in-memory.

**Native result:** `unsigned`.

**Call shape [`lodepng_decode_file`](../image.lm2#L72514):**

```lm2
image\lodepng\lodepng_decode_file(input_out input_w input_h input_filename input_colortype input_bitdepth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5603)

Source: [lodepng.h:164](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L164) · [lodepng.h:170](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170) · [lodepng.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L170)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L170)


<a id="method-capi_61b08626f94e1fb0"></a>
## `lodepng_decode_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Output parameter. Pointer to buffer that will contain the raw pixel data. |
| `w` | `@uint` | Output parameter. Pointer to width of pixel data. |
| `h` | `@uint` | Output parameter. Pointer to height of pixel data. |
| `in` | `const_uchar_ptr` | Memory buffer with the PNG file. |
| `insize` | `size_t` | size of the in buffer. |
| `colortype` | `LodePNGColorType` | the desired color type for the raw output image. See explanation on PNG color types. |
| `bitdepth` | `uint` | the desired bit depth for the raw output image. See explanation on PNG color types. |

**LMX result type:** `uint`.

```c
unsigned lodepng_decode_memory ( unsigned char * * out , unsigned * w , unsigned * h , const unsigned char * in , size_t insize , LodePNGColorType colortype , unsigned bitdepth )
```

Converts PNG data in memory to raw pixel data. After decoding, its size is w * h * (bytes per pixel) bytes larger than initially. Bytes per pixel depends on colortype and bitdepth. Must be freed after usage with free(*out). Note: for 16-bit per channel colors, uses big endian format like PNG does.

**Result:** LodePNG error code (0 means no error).

**Call shape [`lodepng_decode_memory`](../image.lm2#L72570):**

```lm2
image\lodepng\lodepng_decode_memory(input_out input_w input_h input_in input_insize input_colortype input_bitdepth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5577)

Source: [lodepng.h:136](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L136) · [lodepng.h:151](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decode_memory](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L151)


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

**Call shape [`lodepng_decoder_settings_init`](../image.lm2#L72731):**

```lm2
image\lodepng\lodepng_decoder_settings_init(input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5626)

Source: [lodepng.h:848](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848) · [lodepng.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L848)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decoder_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L848)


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

**Call shape [`lodepng_decompress_settings_init`](../image.lm2#L72740):**

```lm2
image\lodepng\lodepng_decompress_settings_init(input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2340)

Source: [lodepng.h:342](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342) · [lodepng.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_decompress_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L342)


<a id="method-capi_b7e11434f67873aa"></a>
## `lodepng_deflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const_uchar_ptr` | Input bytes to compress. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `@const_LodePNGCompressSettings` | Compression options and optional custom compressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_deflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

Compress a buffer with deflate. See RFC 1951. Out buffer must be freed after use.

**Native result:** `unsigned`.

**Call shape [`lodepng_deflate`](../image.lm2#L72326):**

```lm2
image\lodepng\lodepng_deflate(input_out input_outsize input_in input_insize input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2101)

Source: [lodepng.h:1159](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1159) · [lodepng.h:1160](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160) · [lodepng.h:1160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1160)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_deflate](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1160)


<a id="method-capi_ed4873d25120d1e5"></a>
## `lodepng_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGState * state )
```

This function allocates the out buffer with standard malloc and stores the size in *outsize.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_encode`](../image.lm2#L72445):**

```lm2
image\lodepng\lodepng_encode(input_out input_outsize input_image input_w input_h input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6510)

Source: [lodepng.h:1014](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1014) · [lodepng.h:1015](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015) · [example_encode.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L81) · [lodepng.h:1015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1015)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1015)


<a id="method-capi_0c064af48e4e2820"></a>
## `lodepng_encode24`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode24 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

Same as lodepng_encode_memory, but always encodes from 24-bit RGB raw image.

**Native result:** `unsigned`.

**Call shape [`lodepng_encode24`](../image.lm2#L72388):**

```lm2
image\lodepng\lodepng_encode24(input_out input_outsize input_image input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6881)

Source: [lodepng.h:216](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L216) · [lodepng.h:217](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217) · [lodepng.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode24](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L217)


<a id="method-capi_408cd4b16bc67690"></a>
## `lodepng_encode24_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode24_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

Same as lodepng_encode_file, but always encodes from 24-bit RGB raw image.

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

**Native result:** `unsigned`.

**Call shape [`lodepng_encode24_file`](../image.lm2#L72023):**

```lm2
image\lodepng\lodepng_encode24_file(input_filename input_image input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6900)

Source: [lodepng.h:240](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L240) · [lodepng.h:244](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244) · [lodepng.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L244)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode24_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L244)


<a id="method-capi_15df76dd4fba9072"></a>
## `lodepng_encode32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode32 ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h )
```

Same as lodepng_encode_memory, but always encodes from 32-bit RGBA raw image.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_encode32`](../image.lm2#L72398):**

```lm2
image\lodepng\lodepng_encode32(input_out input_outsize input_image input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6877)

Source: [lodepng.h:212](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L212) · [lodepng.h:213](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213) · [example_encode.c:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L58) · [lodepng.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L213)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode32](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L213)


<a id="method-capi_83cc33ae18519da7"></a>
## `lodepng_encode32_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode32_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h )
```

Same as lodepng_encode_file, but always encodes from 32-bit RGBA raw image.

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_encode32_file`](../image.lm2#L72032):**

```lm2
image\lodepng\lodepng_encode32_file(input_filename input_image input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6896)

Source: [lodepng.h:233](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L233) · [lodepng.h:237](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237) · [example_encode.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L43) · [lodepng.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L237)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode32_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L237)


<a id="method-capi_da57b44af1e26f1d"></a>
## `lodepng_encode_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `image` | `const_uchar_ptr` | Raw input pixels described by the image dimensions and color mode. † |
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `colortype` | `LodePNGColorType` | PNG color model, such as grayscale, RGB, palette or RGBA. † |
| `bitdepth` | `uint` | Number of bits per color sample in the selected color model. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode_file ( const char * filename , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

Converts raw pixel data into a PNG file on disk. Same as the other encode functions, but instead takes a filename as output.

NOTE: This overwrites existing files without warning!

NOTE: Wide-character filenames are not supported, you can use an external method
to handle such files and encode in-memory.

**Native result:** `unsigned`.

**Call shape [`lodepng_encode_file`](../image.lm2#L72054):**

```lm2
image\lodepng\lodepng_encode_file(input_filename input_image input_w input_h input_colortype input_bitdepth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6886)

Source: [lodepng.h:221](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L221) · [lodepng.h:229](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229) · [lodepng.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L229)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L229)


<a id="method-capi_91bd9cc5e98c4bfb"></a>
## `lodepng_encode_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Output parameter. Pointer to buffer that will contain the PNG image data. |
| `outsize` | `@size_t` | Output parameter. Pointer to the size in bytes of the out buffer. |
| `image` | `const_uchar_ptr` | The raw pixel data to encode. The size of this buffer should be |
| `w` | `uint` | width of the raw pixel data in pixels. |
| `h` | `uint` | height of the raw pixel data in pixels. |
| `colortype` | `LodePNGColorType` | the color type of the raw input image. See explanation on PNG color types. |
| `bitdepth` | `uint` | the bit depth of the raw input image. See explanation on PNG color types. |

**LMX result type:** `uint`.

```c
unsigned lodepng_encode_memory ( unsigned char * * out , size_t * outsize , const unsigned char * image , unsigned w , unsigned h , LodePNGColorType colortype , unsigned bitdepth )
```

Converts raw pixel data into a PNG image in memory. The colortype and bitdepth of the output PNG image cannot be chosen, they are automatically determined by the colortype, bitdepth and content of the input pixel data. Note: for 16-bit per channel colors, needs big endian format like PNG does. Must be freed after usage with free(*out). w * h * (bytes per pixel), bytes per pixel depends on colortype and bitdepth.

**Result:** LodePNG error code (0 means no error).

**Call shape [`lodepng_encode_memory`](../image.lm2#L72424):**

```lm2
image\lodepng\lodepng_encode_memory(input_out input_outsize input_image input_w input_h input_colortype input_bitdepth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6863)

Source: [lodepng.h:192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L192) · [lodepng.h:208](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encode_memory](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L208)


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

**Call shape [`lodepng_encoder_settings_init`](../image.lm2#L72749):**

```lm2
image\lodepng\lodepng_encoder_settings_init(input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6905)

Source: [lodepng.h:943](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943) · [lodepng.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_encoder_settings_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L943)


<a id="method-capi_239ae9440e2ecd14"></a>
## `lodepng_error_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `uint` | LodePNG error code to describe. † |

**LMX result type:** `const_char_ptr`.

```c
const char * lodepng_error_text ( unsigned code )
```

Returns an English description of the numerical error code.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_error_text`](../image.lm2#L72903):**

```lm2
image\lodepng\lodepng_error_text(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:6926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-6926)

Source: [lodepng.h:307](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L307) · [lodepng.h:308](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308) · [example_decode.c:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L45) · [lodepng.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L308)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_error_text](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L308)


<a id="method-capi_40c443e47b01356f"></a>
## `lodepng_get_bpp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_get_bpp ( const LodePNGColorMode * info )
```

get the total amount of bits per pixel, based on colortype and bitdepth in the struct

**Native result:** `unsigned`.

**Call shape [`lodepng_get_bpp`](../image.lm2#L72825):**

```lm2
image\lodepng\lodepng_get_bpp(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3051)

Source: [lodepng.h:439](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L439) · [lodepng.h:440](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440) · [lodepng.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L440)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_bpp](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L440)


<a id="method-capi_37cb345e892fbf98"></a>
## `lodepng_get_channels`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_get_channels ( const LodePNGColorMode * info )
```

get the amount of color channels used, based on colortype in the struct. If a palette is used, it counts as 1 channel.

**Native result:** `unsigned`.

**Call shape [`lodepng_get_channels`](../image.lm2#L72832):**

```lm2
image\lodepng\lodepng_get_channels(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3055)

Source: [lodepng.h:441](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L441) · [lodepng.h:443](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443) · [lodepng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_channels](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L443)


<a id="method-capi_0038fb10a1c85897"></a>
## `lodepng_get_raw_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `uint` | Width of the input image. † |
| `h` | `uint` | Height of the input image. † |
| `color` | `@const_LodePNGColorMode` | Color mode used to calculate the raw pixel-storage size. † |

**LMX result type:** `size_t`.

```c
size_t lodepng_get_raw_size ( unsigned w , unsigned h , const LodePNGColorMode * color )
```

Returns the byte size of a raw image buffer with given width, height and color mode

**Native result:** `size_t`.

**Call shape [`lodepng_get_raw_size`](../image.lm2#L72684):**

```lm2
image\lodepng\lodepng_get_raw_size(input_w input_h input_color)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3091)

Source: [lodepng.h:461](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L461) · [lodepng.h:462](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462) · [lodepng.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L462)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_get_raw_size](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L462)


<a id="method-capi_6e0d2b2b7b32df77"></a>
## `lodepng_has_palette_alpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_has_palette_alpha ( const LodePNGColorMode * info )
```

only returns true if there is a palette and there is a value in the palette with alpha < 255. Loops through the palette to check this.

**Native result:** `unsigned`.

**Call shape [`lodepng_has_palette_alpha`](../image.lm2#L72839):**

```lm2
image\lodepng\lodepng_has_palette_alpha(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3071)

Source: [lodepng.h:450](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L450) · [lodepng.h:452](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452) · [lodepng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_has_palette_alpha](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L452)


<a id="method-capi_2b3eeeea8f4cc6d0"></a>
## `lodepng_huffman_code_lengths`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lengths` | `@uint` | Output array receiving the Huffman code length for each symbol. † |
| `frequencies` | `const_uint_ptr` | Occurrence frequencies of the input symbols. † |
| `numcodes` | `size_t` | Number of symbols and entries in the frequency/length arrays. † |
| `maxbitlen` | `uint` | Maximum permitted Huffman code length in bits. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_huffman_code_lengths ( unsigned * lengths , const unsigned * frequencies , size_t numcodes , unsigned maxbitlen )
```

Find length-limited Huffman code for given frequencies. This function is in the public interface only for tests, it's used internally by lodepng_deflate.

**Native result:** `unsigned`.

**Call shape [`lodepng_huffman_code_lengths`](../image.lm2#L72649):**

```lm2
image\lodepng\lodepng_huffman_code_lengths(input_lengths input_frequencies input_numcodes input_maxbitlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-934)

Source: [lodepng.h:1152](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1152) · [lodepng.h:1156](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156) · [lodepng.h:1156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1156)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_huffman_code_lengths](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1156)


<a id="method-capi_68eb03b9f9913253"></a>
## `lodepng_inflate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `@const_LodePNGDecompressSettings` | Decompression options and optional custom decompressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inflate ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

Inflate a buffer. Inflate is the decompression step of deflate. Out buffer must be freed after use.

**Native result:** `unsigned`.

**Call shape [`lodepng_inflate`](../image.lm2#L72357):**

```lm2
image\lodepng\lodepng_inflate(input_out input_outsize input_in input_insize input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-1399)

Source: [lodepng.h:1124](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1124) · [lodepng.h:1125](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125) · [lodepng.h:1125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1125)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_inflate](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1125)


<a id="method-capi_ca76d96009c1d12e"></a>
## `lodepng_info_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_info_cleanup ( LodePNGInfo * info )
```

destructs the LodePNGInfo and brings it to invalid state, requiring lodepng_info_init again before reusing it

**Native result:** `void`.

**Call shape [`lodepng_info_cleanup`](../image.lm2#L72783):**

```lm2
image\lodepng\lodepng_info_cleanup(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3404)

Source: [lodepng.h:774](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L774) · [lodepng.h:775](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775) · [lodepng.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L775)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L775)


<a id="method-capi_bac932605d2c4710"></a>
## `lodepng_info_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGInfo` | Destination storage for the operation result. † |
| `source` | `@const_LodePNGInfo` | Source data used by the operation. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_info_copy ( LodePNGInfo * dest , const LodePNGInfo * source )
```

return value is error code (0 means no error)

**Native result:** `unsigned`.

**Call shape [`lodepng_info_copy`](../image.lm2#L72242):**

```lm2
image\lodepng\lodepng_info_copy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3417)

Source: [lodepng.h:776](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L776) · [lodepng.h:777](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L777)


<a id="method-capi_ba40e23a73f71ee1"></a>
## `lodepng_info_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |

```c
void lodepng_info_init ( LodePNGInfo * info )
```

init, cleanup and copy functions to use with this struct

**Native result:** `void`.

**Call shape [`lodepng_info_init`](../image.lm2#L72789):**

```lm2
image\lodepng\lodepng_info_init(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3357)

Source: [lodepng.h:772](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L772) · [lodepng.h:773](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773) · [lodepng.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L773)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_info_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L773)


<a id="method-capi_3b6e607ec23b22e4"></a>
## `lodepng_inspect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `w` | `@uint` | Width of the decoded image. † |
| `h` | `@uint` | Height of the decoded image. † |
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inspect ( unsigned * w , unsigned * h , LodePNGState * state , const unsigned char * in , size_t insize )
```

Read the PNG header, but not the actual data. This returns only the information that is in the IHDR chunk of the PNG, such as width, height and color type. The information is placed in the info_png field of the LodePNGState.

**Native result:** `unsigned`.

**Call shape [`lodepng_inspect`](../image.lm2#L72669):**

```lm2
image\lodepng\lodepng_inspect(input_w input_h input_state input_in input_insize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:4403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-4403)

Source: [lodepng.h:988](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L988) · [lodepng.h:993](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993) · [lodepng.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L993)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_inspect](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L993)


<a id="method-capi_948828f91e37bfec"></a>
## `lodepng_inspect_chunk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `pos` | `size_t` | Byte offset of the chunk to inspect in the PNG input. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_inspect_chunk ( LodePNGState * state , size_t pos , const unsigned char * in , size_t insize )
```

Reads one metadata chunk (other than IHDR, which is handled by lodepng_inspect) of the PNG file and outputs what it read in the state. Returns error code on failure. Use lodepng_inspect first with a new state, then e.g. lodepng_chunk_find_const to find the desired chunk type, and if non null use lodepng_inspect_chunk (with chunk_pointer - start_of_file as pos). Supports most metadata chunks from the PNG standard (gAMA, bKGD, tEXt, ...). Ignores unsupported, unknown, non-metadata or IHDR chunks (without error). Requirements: &in[pos] must point to start of a chunk, must use regular lodepng_inspect first since format of most other chunks depends on IHDR, and if there is a PLTE chunk, that one must be inspected before tRNS or bKGD.

**Native result:** `unsigned`.

**Call shape [`lodepng_inspect_chunk`](../image.lm2#L72274):**

```lm2
image\lodepng\lodepng_inspect_chunk(input_state input_pos input_in input_insize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5252)

Source: [lodepng.h:998](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L998) · [lodepng.h:1010](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010) · [lodepng.h:1010](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1010)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_inspect_chunk](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1010)


<a id="method-capi_30f6ba5737c95875"></a>
## `lodepng_is_alpha_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_alpha_type ( const LodePNGColorMode * info )
```

has it got an alpha channel? (only colortype 2 or 6)

**Native result:** `unsigned`.

**Call shape [`lodepng_is_alpha_type`](../image.lm2#L72845):**

```lm2
image\lodepng\lodepng_is_alpha_type(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3063)

Source: [lodepng.h:446](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L446) · [lodepng.h:447](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447) · [lodepng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_alpha_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L447)


<a id="method-capi_d1be6f62220fd214"></a>
## `lodepng_is_greyscale_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_greyscale_type ( const LodePNGColorMode * info )
```

is it a grayscale type? (only colortype 0 or 4)

**Native result:** `unsigned`.

**Call shape [`lodepng_is_greyscale_type`](../image.lm2#L72851):**

```lm2
image\lodepng\lodepng_is_greyscale_type(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3059)

Source: [lodepng.h:444](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L444) · [lodepng.h:445](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445) · [lodepng.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L445)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_greyscale_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L445)


<a id="method-capi_e83b982bac299758"></a>
## `lodepng_is_palette_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@const_LodePNGColorMode` | Color-mode description, including sample depth and optional palette. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_is_palette_type ( const LodePNGColorMode * info )
```

has it got a palette? (only colortype 3)

**Native result:** `unsigned`.

**Call shape [`lodepng_is_palette_type`](../image.lm2#L72857):**

```lm2
image\lodepng\lodepng_is_palette_type(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3067)

Source: [lodepng.h:448](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L448) · [lodepng.h:449](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449) · [lodepng.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L449)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_is_palette_type](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L449)


<a id="method-capi_849b11263f6983ce"></a>
## `lodepng_load_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | output parameter, contains pointer to loaded buffer. |
| `outsize` | `@size_t` | output parameter, size of the allocated out buffer |
| `filename` | `const_char_ptr` | the path to the file to load |

**LMX result type:** `uint`.

```c
unsigned lodepng_load_file ( unsigned char * * out , size_t * outsize , const char * filename )
```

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_load_file`](../image.lm2#L72291):**

```lm2
image\lodepng\lodepng_load_file(input_out input_outsize input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-377)

Source: [lodepng.h:1168](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1168) · [lodepng.h:1179](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179) · [example_decode.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L63)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_load_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1179)


<a id="method-capi_88412c455afefd04"></a>
## `lodepng_palette_add`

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

add 1 color to the palette

**Native result:** `unsigned`.

**Call shape [`lodepng_palette_add`](../image.lm2#L72143):**

```lm2
image\lodepng\lodepng_palette_add(input_info input_r input_g input_b input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3033)

Source: [lodepng.h:435](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L435) · [lodepng.h:436](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436) · [lodepng.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_palette_add](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L436)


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

**Call shape [`lodepng_palette_clear`](../image.lm2#L72704):**

```lm2
image\lodepng\lodepng_palette_clear(input_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3027)

Source: [lodepng.h:434](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434) · [lodepng.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_palette_clear](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L434)


<a id="method-capi_cb9fea4228524dbd"></a>
## `lodepng_save_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_uchar_ptr` | the buffer to write |
| `buffersize` | `size_t` | size of the buffer to write |
| `filename` | `const_char_ptr` | the path to the file to save to |

**LMX result type:** `uint`.

```c
unsigned lodepng_save_file ( const unsigned char * buffer , size_t buffersize , const char * filename )
```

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

**Call shape [`lodepng_save_file`](../image.lm2#L72111):**

```lm2
image\lodepng\lodepng_save_file(input_buffer input_buffersize input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-387)

Source: [lodepng.h:1181](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1181) · [lodepng.h:1192](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192) · [example_encode.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_encode.c#L59)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_save_file](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1192)


<a id="method-capi_a0534406bb2d535b"></a>
## `lodepng_set_exif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `exif` | `const_uchar_ptr` | Exif metadata bytes to store in the PNG information structure. † |
| `exif_size` | `uint` | Length or extent of the data referenced by `exif`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_set_exif ( LodePNGInfo * info , const unsigned char * exif , unsigned exif_size )
```

replaces if exists

**Native result:** `unsigned`.

**Call shape [`lodepng_set_exif`](../image.lm2#L72229):**

```lm2
image\lodepng\lodepng_set_exif(input_info input_exif input_exif_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3332)

Source: [lodepng.h:791](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L791) · [lodepng.h:792](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792) · [lodepng.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L792)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_set_exif](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L792)


<a id="method-capi_a2bd5d6cc416f4a3"></a>
## `lodepng_set_icc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `info` | `@LodePNGInfo` | PNG metadata structure whose ancillary information is accessed or changed. † |
| `name` | `const_char_ptr` | Name identifying the embedded ICC color profile. † |
| `profile` | `const_uchar_ptr` | Bytes of the ICC color profile to store. † |
| `profile_size` | `uint` | Length or extent of the data referenced by `profile`. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_set_icc ( LodePNGInfo * info , const char * name , const unsigned char * profile , unsigned profile_size )
```

replaces if exists

**Native result:** `unsigned`.

**Call shape [`lodepng_set_icc`](../image.lm2#L72214):**

```lm2
image\lodepng\lodepng_set_icc(input_info input_name input_profile input_profile_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-3298)

Source: [lodepng.h:787](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L787) · [lodepng.h:788](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788) · [lodepng.h:788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L788)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_set_icc](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L788)


<a id="method-capi_6d79e94d0697cc07"></a>
## `lodepng_state_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

```c
void lodepng_state_cleanup ( LodePNGState * state )
```

destructs the LodePNGState and brings it to invalid state, requiring lodepng_info_init again before reusing it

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_state_cleanup`](../image.lm2#L72799):**

```lm2
image\lodepng\lodepng_state_cleanup(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5656)

Source: [lodepng.h:973](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L973) · [lodepng.h:974](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974) · [example_decode.c:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L98)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_cleanup](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L974)


<a id="method-capi_75c730d77e3b3d6b"></a>
## `lodepng_state_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |
| `source` | `@const_LodePNGState` | PNG codec state combining settings and image metadata. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_state_copy ( LodePNGState * dest , const LodePNGState * source )
```

return value is error code (0 means no error)

**Native result:** `unsigned`.

**Call shape [`lodepng_state_copy`](../image.lm2#L72255):**

```lm2
image\lodepng\lodepng_state_copy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5661)

Source: [lodepng.h:975](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L975) · [lodepng.h:976](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_copy](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L976)


<a id="method-capi_30e20f4112017807"></a>
## `lodepng_state_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@LodePNGState` | PNG codec state combining settings and image metadata. † |

```c
void lodepng_state_init ( LodePNGState * state )
```

init, cleanup and copy functions to use with this struct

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: zlib. Execution: NOT_RUN. Source prerequisites: Имена входного/выходного файла задаются аргументами.

**Call shape [`lodepng_state_init`](../image.lm2#L72805):**

```lm2
image\lodepng\lodepng_state_init(input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:5644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-5644)

Source: [lodepng.h:971](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L971) · [lodepng.h:972](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972) · [example_decode.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/lodepng/examples/example_decode.c#L86)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_state_init](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L972)


<a id="method-capi_1deed667362136f4"></a>
## `lodepng_zlib_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const_uchar_ptr` | Input bytes to compress. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `@const_LodePNGCompressSettings` | Compression options and optional custom compressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_zlib_compress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGCompressSettings * settings )
```

Compresses data with Zlib. Reallocates the out buffer and appends the data. Zlib adds a small header and trailer around the deflate data. The data is output in the format of the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

**Native result:** `unsigned`.

**Call shape [`lodepng_zlib_compress`](../image.lm2#L72338):**

```lm2
image\lodepng\lodepng_zlib_compress(input_out input_outsize input_in input_insize input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2241)

Source: [lodepng.h:1141](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1141) · [lodepng.h:1148](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148) · [lodepng.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_zlib_compress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1148)


<a id="method-capi_f23d619238289cc6"></a>
## `lodepng_zlib_decompress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Storage for the result produced by the operation. † |
| `outsize` | `@size_t` | Length or extent of the data referenced by `out`. † |
| `in` | `const_uchar_ptr` | Encoded PNG, zlib or DEFLATE bytes consumed by this decoding operation. † |
| `insize` | `size_t` | Length or extent of the data referenced by `in`. † |
| `settings` | `@const_LodePNGDecompressSettings` | Decompression options and optional custom decompressor callbacks. † |

**LMX result type:** `uint`.

```c
unsigned lodepng_zlib_decompress ( unsigned char * * out , size_t * outsize , const unsigned char * in , size_t insize , const LodePNGDecompressSettings * settings )
```

Decompresses Zlib data. Reallocates the out buffer and appends the data. The data must be according to the zlib specification. Either, *out must be NULL and *outsize must be 0, or, *out must be a valid buffer and *outsize its size in bytes. out must be freed by user after usage.

**Native result:** `unsigned`.

**Call shape [`lodepng_zlib_decompress`](../image.lm2#L72369):**

```lm2
image\lodepng\lodepng_zlib_decompress(input_out input_outsize input_in input_insize input_settings)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation in original .cpp:** [lodepng.cpp:2202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flodepng%2Flodepng.cpp&lang=en#line-2202)

Source: [lodepng.h:1129](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1129) · [lodepng.h:1135](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135) · [lodepng.h:1135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lodepng/lodepng.h#L1135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: lodepng: lodepng_zlib_decompress](https://github.com/lvandeve/lodepng/blob/7b2893e35891c0c85bee5595caafaf3c2044b409/lodepng.h#L1135)
