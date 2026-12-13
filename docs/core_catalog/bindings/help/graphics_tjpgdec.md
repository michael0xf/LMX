# graphics:tjpgdec — method reference

Pinned source version: `R0.03 + official patch1 (2023-05-17; build view)`. License: ChaN permissive notice.

<a id="example"></a>
## LMX example · `jd_prepare`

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

[`jd_prepare`](#method-capi_2d369764c2d816c7)

## Practical examples

- [Receive decoded JPEG blocks](#scenario-more_systems_jpeg_blocks)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_ad25fd77f65640fe"></a>
## `jd_decomp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jd` | `@JDEC` | Initialized decompression object |
| `outfunc` | `jd_decomp_outfunc_callback` | RGB output function |
| `scale` | `uint8_t` | Output de-scaling factor (0 to 3) |

**LMX result type:** `JRESULT`.

```c
JRESULT jd_decomp ( JDEC * jd , int ( * outfunc ) ( JDEC * , void * , JRECT * ) , uint8_t scale )
```

**Native result:** `JRESULT`.

**Call shape [`jd_decomp`](../image.lm2#L82577):**

```lm2
image\tjpgdec\jd_decomp(input_jd input_outfunc input_scale)
```

**C implementation:** [tjpgd.c:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1118)

Source: [tjpgd.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-95) · [LMX adapter: image.lm2:82568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82568) · [tjpgd.c:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1119) · [tjpgd.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1120) · [tjpgd.c:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-1121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: JPEG](https://en.wikipedia.org/wiki/JPEG) · [Author's source: tjpgdec](https://elm-chan.org/fsw/tjpgd/00index.html)


<a id="method-capi_2d369764c2d816c7"></a>
## `jd_prepare`

TJpgDec API functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jd` | `@JDEC` | Blank decompressor object |
| `infunc` | `jd_prepare_infunc_callback` | JPEG strem input function |
| `pool` | `@` | Working buffer for the decompression session |
| `sz_pool` | `size_t` | Size of working buffer |
| `dev` | `@` | I/O device identifier for the session |

**LMX result type:** `JRESULT`.

```c
JRESULT jd_prepare ( JDEC * jd , size_t ( * infunc ) ( JDEC * , uint8_t * , size_t ) , void * pool , size_t sz_pool , void * dev )
```

**Native result:** `JRESULT`.

**Call shape [`jd_prepare`](../image.lm2#L82596):**

```lm2
image\tjpgdec\jd_prepare(input_jd input_infunc input_pool input_sz_pool input_dev)
```

**C implementation:** [tjpgd.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-962)

Source: [tjpgd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-93) · [LMX adapter: image.lm2:82582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82582) · [tjpgd.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.h&lang=en#line-94) · [LMX adapter: image.lm2:82582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82582) · [tjpgd.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-967) · [tjpgd.c:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-964) · [tjpgd.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-963) · [tjpgd.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-965) · [tjpgd.c:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftjpgdec%2Fsrc%2Ftjpgd.c&lang=en#line-966)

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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_jpeg_blocks.lm3&lang=en&ref=main#line-1)
