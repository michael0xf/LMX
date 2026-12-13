# graphics:tpng — method reference

Pinned source version: `v1.0`. License: MIT including tinfl notices.

<a id="example"></a>
## LMX example · `tpng_get_rgba`

Supply eight zero bytes in place of a PNG signature. Initialize the width and height outputs to 99.

```lm2
TryPng:
    const: @uint8_t: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size := 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

The decoder returns a null pointer and clears both dimensions. Sizes from an earlier image cannot leak into the result.

[`tpng_get_rgba`](#method-capi_fccffc9fb2add23b)

## Practical examples

- [Read PNG opacity](#scenario-more_systems_tpng_rgba)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rawData` | `const: @uint8_t` | Encoded PNG data to decode to RGBA pixels. † |
| `rawSize` | `uint32_t` | Length of the encoded PNG data in bytes. † |
| `w` | `@uint32_t` | Result location for the decoded image width. † |
| `h` | `@uint32_t` | Result location for the decoded image height. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

**Native result:** `uint8_t *`.

**Call shape [`tpng_get_rgba`](../image.lm2#L82618):**

```lm2
image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
```

**C implementation:** [tpng.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

Source: [tpng.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-43) · [LMX adapter: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82606) · [tpng.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82606) · [tpng.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82606)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: tpng.h:45 (tpng: tpng_get_rgba)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.h&lang=en#line-45) · [LMX adapter: image.lm2:82606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-82606)

<a id="scenario-more_systems_tpng_rgba"></a>
**Read PNG opacity**

Give tPNG a two-pixel PNG: opaque red and half-transparent green. The result contains RGBA pixels independently of the PNG storage layout.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsTpngRgba:
    return: int
    run:
        uint: width := 0
        uint: height := 0
        []uchar: expected := [255 0 0 255 0 255 0 128]
        @uchar: rgba := image\tpng\tpng_get_rgba(@SystemsFixtures\png[0] length(SystemsFixtures\png) @width @height)
        Standard\assert(rgba != 0 && width = 2 && height = 1)
        Standard\assert(Standard\memcmp(rgba @expected[0] 8) = 0)
        Standard\free(rgba)
        Standard\puts("PNG: opaque red and translucent green")
        return: 0
```

The dimensions are 2 × 1. The pixels are (255, 0, 0, 255) and (0, 255, 0, 128). The application frees the output buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tpng_rgba.lm3&lang=en&ref=main#line-1)
