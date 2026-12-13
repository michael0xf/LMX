# graphics:libspng — method reference

Pinned source version: `v0.7.4`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `spng_decoded_image_size`

Load a 1 × 1 PNG into the decoder. Select RGBA8 (code 1), which uses four bytes for colour and opacity. Reserve a size field.

```lm2
PixelStorage:
    @image\libspng\spng_ctx: decoder
    @size_t: byteCount
    return: int
    run:
        int: format := 1
        return: image\libspng\spng_decoded_image_size(decoder format byteCount)
```

On success the function returns 0 and writes 4 to `byteCount`. Read the output size only after checking the status.

[`spng_decoded_image_size`](#method-capi_990f3d70ee3bd816)

## Practical examples

- [Size a buffer and decode PNG with libspng](#scenario-more_systems_spng_decode)

## Function examples

[`spng_get_bkgd`](#worked-capi_6fb9848c8f91d4d8) · [`spng_strerror`](#worked-capi_62a2bb3ea6e3219e)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_c6d7dccb26ef706d"></a>
## `spng_ctx_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |

```c
SPNG_API void spng_ctx_free ( spng_ctx * ctx )
```

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    /* User owns the buffer after a successful call */
    free(png_buf);

encode_error:

    spng_ctx_free(ctx);

    return ret;
}

const char *color_type_str(enum spng_color_type color_type)
{
    switch(color_type)
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_ctx_free`](../image.lm2#L67809):**

```lm2
image\libspng\spng_ctx_free(input_ctx)
```

**C implementation:** [spng.c:4949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4949)

Source: [spng.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-444) · [LMX adapter: image.lm2:67805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67805) · [example.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-59)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:444 (libspng: spng_ctx_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-444) · [LMX adapter: image.lm2:67805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67805)


<a id="method-capi_392bf2aedb4d1f23"></a>
## `spng_ctx_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `int` | Flags selecting PNG context capabilities, including encoder mode. † |

**LMX result type:** `@spng_ctx`.

```c
SPNG_API spng_ctx * spng_ctx_new ( int flags )
```

**Native result:** `spng_ctx *`.

**Upstream usage excerpt:**

```c
int ret = 0;
spng_ctx *ctx = NULL;
struct spng_ihdr ihdr = {0}; /* zero-initialize to set valid defaults */

/* Creating an encoder context requires a flag */
ctx = spng_ctx_new(SPNG_CTX_ENCODER);

/* Encode to internal buffer managed by the library */
spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

/* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

/* Set image properties, this determines the destination image format */
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_ctx_new`](../image.lm2#L67104):**

```lm2
image\libspng\spng_ctx_new(input_flags)
```

**C implementation:** [spng.c:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4878)

Source: [spng.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-442) · [LMX adapter: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67099) · [example.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-14) · [spng.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-442) · [LMX adapter: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67099)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:442 (libspng: spng_ctx_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-442) · [LMX adapter: image.lm2:67099](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67099)

<a id="scenario-more_systems_spng_decode"></a>
**Size a buffer and decode PNG with libspng**

Attach a two-pixel PNG to a context and ask for the output size in RGBA8. The 8 in RGBA8 means eight bits per channel.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/graphics_libspng.lm2"
include: "fixtures/more_systems_media.lm3"

MoreSystemsSpngDecode:
    return: int
    run:
        @image\libspng\spng_ctx: context := image\libspng\spng_ctx_new(0)
        Standard\assert(context != 0)
        Standard\assert(image\libspng\spng_set_png_buffer(context @SystemsFixtures\png[0] length(SystemsFixtures\png)) = 0)
        size_t: size := 0
        Standard\assert(image\libspng\spng_decoded_image_size(context SpngNative\SPNG_FMT_RGBA8() @size) = 0 && size = 8)
        [8]uchar: pixels
        []uchar: expected := [255 0 0 255 0 255 0 128]
        Standard\assert(image\libspng\spng_decode_image(context @pixels[0] 8 SpngNative\SPNG_FMT_RGBA8() 0) = 0)
        Standard\assert(Standard\memcmp(@pixels[0] @expected[0] 8) = 0)
        image\libspng\spng_ctx_free(context)
        Standard\puts("libspng: 8 RGBA bytes decoded")
        return: 0
```

Eight output bytes are required. Decoding preserves the green pixel’s opacity and all other channels; the context is released separately from the application buffer.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_spng_decode.lm3&lang=en&ref=main#line-1)


<a id="method-capi_88061e21f91406c0"></a>
## `spng_ctx_new2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alloc` | `@struct_spng_alloc` | Custom allocation functions used by the PNG context. † |
| `flags` | `int` | Flags selecting PNG context capabilities, including encoder mode. † |

**LMX result type:** `@spng_ctx`.

```c
SPNG_API spng_ctx * spng_ctx_new2 ( struct spng_alloc * alloc , int flags )
```

**Native result:** `spng_ctx *`.

**Call shape [`spng_ctx_new2`](../image.lm2#L67777):**

```lm2
image\libspng\spng_ctx_new2(input_alloc input_flags)
```

**C implementation:** [spng.c:4891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4891)

Source: [spng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-443) · [LMX adapter: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67770) · [spng.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-443) · [LMX adapter: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:443 (libspng: spng_ctx_new2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-443) · [LMX adapter: image.lm2:67770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67770)


<a id="method-capi_8713fcb90bc83a7c"></a>
## `spng_decode_chunks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_decode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Call shape [`spng_decode_chunks`](../image.lm2#L67796):**

```lm2
image\libspng\spng_decode_chunks(input_ctx)
```

**C implementation:** [spng.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3608)

Source: [spng.h:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-471) · [LMX adapter: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:471 (libspng: spng_decode_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-471) · [LMX adapter: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

Decode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `len` | `size_t` | Capacity of the destination pixel buffer in bytes. † |
| `fmt` | `int` | Requested output pixel format. † |
| `flags` | `int` | Flags controlling PNG decoding and progressive processing. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_decode_image ( spng_ctx * ctx , void * out , size_t len , int fmt , int flags )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    goto error;
}*/

/* Alternatively you can decode the image progressively,
   this requires an initialization step. */
ret = spng_decode_image(ctx, NULL, 0, fmt, SPNG_DECODE_PROGRESSIVE);

if(ret)
{
    printf("progressive spng_decode_image() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_decode_image`](../image.lm2#L67285):**

```lm2
image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
```

**C implementation:** [spng.c:3618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3618)

Source: [spng.h:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-465) · [LMX adapter: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271) · [spng.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-466) · [LMX adapter: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271) · [example.c:182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-182) · [spng.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-466) · [LMX adapter: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:466 (libspng: spng_decode_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-466) · [LMX adapter: image.lm2:67271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67271)


<a id="method-capi_9b1d4c0ba9c35ee1"></a>
## `spng_decode_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `len` | `size_t` | Capacity of the destination pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_decode_row ( spng_ctx * ctx , void * out , size_t len )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
do
{
    ret = spng_get_row_info(ctx, &row_info);
    if(ret) break;

    ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
}
while(!ret);

if(ret != SPNG_EOI)
{
    printf("progressive decode error: %s\n", spng_strerror(ret));

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_decode_row`](../image.lm2#L67258):**

```lm2
image\libspng\spng_decode_row(input_ctx input_out input_len)
```

**C implementation:** [spng.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3551)

Source: [spng.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-470) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249) · [example.c:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-200) · [spng.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-470) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:470 (libspng: spng_decode_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-470) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

Progressive decode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `out` | `@` | Storage for the result produced by the operation. † |
| `len` | `size_t` | Capacity of the destination pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_decode_scanline ( spng_ctx * ctx , void * out , size_t len )
```

**Native result:** `int`.

**Call shape [`spng_decode_scanline`](../image.lm2#L67266):**

```lm2
image\libspng\spng_decode_scanline(input_ctx input_out input_len)
```

**C implementation:** [spng.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3289)

Source: [spng.h:468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-468) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249) · [spng.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-469) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249) · [spng.h:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-469) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:469 (libspng: spng_decode_scanline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-469) · [LMX adapter: image.lm2:67249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67249)


<a id="method-capi_990f3d70ee3bd816"></a>
## `spng_decoded_image_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `fmt` | `int` | Requested output pixel format. † |
| `len` | `@size_t` | Result location for the required decoded-image byte size. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_decoded_image_size ( spng_ctx * ctx , int fmt , size_t * len )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/* With SPNG_FMT_PNG indexed color images are output as palette indices,
   pick another format to expand them. */
if(ihdr.color_type == SPNG_COLOR_TYPE_INDEXED) fmt = SPNG_FMT_RGB8;

ret = spng_decoded_image_size(ctx, fmt, &image_size);

if(ret) goto error;

image = malloc(image_size);

if(image == NULL) goto error;

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_decoded_image_size`](../image.lm2#L67232):**

```lm2
image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
```

**C implementation:** [spng.c:5360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5360)

Source: [spng.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-463) · [LMX adapter: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67223) · [example.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-163) · [spng.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-463) · [LMX adapter: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67223)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:463 (libspng: spng_decoded_image_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-463) · [LMX adapter: image.lm2:67223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67223)


<a id="method-capi_e8f0e78507f64cd6"></a>
## `spng_encode_chunks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Call shape [`spng_encode_chunks`](../image.lm2#L67801):**

```lm2
image\libspng\spng_encode_chunks(input_ctx)
```

**C implementation:** [spng.c:4703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4703)

Source: [spng.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-482) · [LMX adapter: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:482 (libspng: spng_encode_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-482) · [LMX adapter: image.lm2:67791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67791)


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

Encode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `img` | `const: @` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |
| `fmt` | `int` | Format of the supplied raw pixels. † |
| `flags` | `int` | Flags controlling PNG encoding and finalization. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
/* When encoding fmt is the source format */
/* SPNG_FMT_PNG is a special value that matches the format in ihdr */
fmt = SPNG_FMT_PNG;

/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

if(ret)
{
    printf("spng_encode_image() error: %s\n", spng_strerror(ret));
    goto encode_error;
}

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_encode_image`](../image.lm2#L67164):**

```lm2
image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
```

**C implementation:** [spng.c:4737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4737)

Source: [spng.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-476) · [LMX adapter: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67150) · [spng.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67150) · [example.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-35) · [spng.h:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67150)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:477 (libspng: spng_encode_image)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-477) · [LMX adapter: image.lm2:67150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67150)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `row` | `const: @` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Native result:** `int`.

**Call shape [`spng_encode_row`](../image.lm2#L67131):**

```lm2
image\libspng\spng_encode_row(input_ctx input_row input_len)
```

**C implementation:** [spng.c:4694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4694)

Source: [spng.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67122) · [spng.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:481 (libspng: spng_encode_row)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-481) · [LMX adapter: image.lm2:67122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67122)


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

Progressive encode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `scanline` | `const: @` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

**Native result:** `int`.

**Call shape [`spng_encode_scanline`](../image.lm2#L67145):**

```lm2
image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
```

**C implementation:** [spng.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4685)

Source: [spng.h:479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-479) · [LMX adapter: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67135) · [spng.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67135) · [spng.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67135)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:480 (libspng: spng_encode_scanline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-480) · [LMX adapter: image.lm2:67135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67135)


<a id="method-capi_6fb9848c8f91d4d8"></a>
## `spng_get_bkgd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `bkgd` | `@struct_spng_bkgd` | Result storage for the suggested PNG background color. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Call shape [`spng_get_bkgd`](../image.lm2#L67351):**

```lm2
image\libspng\spng_get_bkgd(input_ctx input_bkgd)
```

<a id="worked-capi_6fb9848c8f91d4d8"></a>
**LMX example · `spng_get_bkgd`**

Compare the result of `spng_get_bkgd` with a reference value `expected` of the same type.

```lm2
int: observed := image\libspng\spng_get_bkgd(ctx bkgd)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [spng.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5508)

Source: [spng.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344) · [spng.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:495 (libspng: spng_get_bkgd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-495) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344)


<a id="method-capi_deaede90f813cb30"></a>
## `spng_get_chrm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chrm` | `@struct_spng_chrm` | Result storage for the primary chromaticities and white point. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Call shape [`spng_get_chrm`](../image.lm2#L67369):**

```lm2
image\libspng\spng_get_chrm(input_ctx input_chrm)
```

**C implementation:** [spng.c:5403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5403)

Source: [spng.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362) · [spng.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:487 (libspng: spng_get_chrm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-487) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362)


<a id="method-capi_d63205329bc59ec6"></a>
## `spng_get_chrm_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chrm_int` | `@struct_spng_chrm_int` | Result storage for the integer-scaled primary chromaticities and white point. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Call shape [`spng_get_chrm_int`](../image.lm2#L67388):**

```lm2
image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
```

**C implementation:** [spng.c:5419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5419)

Source: [spng.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380) · [spng.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:488 (libspng: spng_get_chrm_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-488) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380)


<a id="method-capi_320bdd9d66326134"></a>
## `spng_get_chunk_limits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chunk_size` | `@size_t` | Result location for the individual-chunk byte limit. † |
| `cache_size` | `@size_t` | Result location for the total chunk-cache byte limit. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_chunk_limits ( spng_ctx * ctx , size_t * chunk_size , size_t * cache_size )
```

**Native result:** `int`.

**Call shape [`spng_get_chunk_limits`](../image.lm2#L67325):**

```lm2
image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

**C implementation:** [spng.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5171)

Source: [spng.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67316) · [spng.h:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67316)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:456 (libspng: spng_get_chunk_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-456) · [LMX adapter: image.lm2:67316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67316)


<a id="method-capi_933bb68d5148cb4a"></a>
## `spng_get_exif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `exif` | `@struct_spng_exif` | Result storage for the Exif metadata. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Call shape [`spng_get_exif`](../image.lm2#L67407):**

```lm2
image\libspng\spng_get_exif(input_ctx input_exif)
```

**C implementation:** [spng.c:5595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5595)

Source: [spng.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400) · [spng.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:504 (libspng: spng_get_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-504) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400)


<a id="method-capi_eee11fabec716af0"></a>
## `spng_get_gama`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `gamma` | `@double` | Result location for the PNG gamma value in the representation requested by this function. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_gama ( spng_ctx * ctx , double * gamma )
```

**Native result:** `int`.

**Call shape [`spng_get_gama`](../image.lm2#L67297):**

```lm2
image\libspng\spng_get_gama(input_ctx input_gamma)
```

**C implementation:** [spng.c:5428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5428)

Source: [spng.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67290) · [spng.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67290)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:489 (libspng: spng_get_gama)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-489) · [LMX adapter: image.lm2:67290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67290)


<a id="method-capi_b5d0a2e23610f60c"></a>
## `spng_get_gama_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `gama_int` | `@uint32_t` | Result location for the PNG gamma value in the representation requested by this function. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_gama_int ( spng_ctx * ctx , uint32_t * gama_int )
```

**Native result:** `int`.

**Call shape [`spng_get_gama_int`](../image.lm2#L67687):**

```lm2
image\libspng\spng_get_gama_int(input_ctx input_gama_int)
```

**C implementation:** [spng.c:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5438)

Source: [spng.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67679) · [spng.h:490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:490 (libspng: spng_get_gama_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-490) · [LMX adapter: image.lm2:67679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67679)


<a id="method-capi_cd6e764b40429fae"></a>
## `spng_get_hist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `hist` | `@struct_spng_hist` | Result storage for the PNG palette-use histogram. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Call shape [`spng_get_hist`](../image.lm2#L67425):**

```lm2
image\libspng\spng_get_hist(input_ctx input_hist)
```

**C implementation:** [spng.c:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5517)

Source: [spng.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418) · [spng.h:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:496 (libspng: spng_get_hist)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-496) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418)


<a id="method-capi_9cc24b9f62e4ac59"></a>
## `spng_get_iccp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `iccp` | `@struct_spng_iccp` | Result storage for the embedded ICC color profile. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Call shape [`spng_get_iccp`](../image.lm2#L67443):**

```lm2
image\libspng\spng_get_iccp(input_ctx input_iccp)
```

**C implementation:** [spng.c:5448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5448)

Source: [spng.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436) · [spng.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:491 (libspng: spng_get_iccp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-491) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436)


<a id="method-capi_4a54a57ee691bae0"></a>
## `spng_get_ihdr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `ihdr` | `@struct_spng_ihdr` | Result storage for the PNG image-header fields. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

if(ret)
{
    printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_get_ihdr`](../image.lm2#L67461):**

```lm2
image\libspng\spng_get_ihdr(input_ctx input_ihdr)
```

**C implementation:** [spng.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5373)

Source: [spng.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-484) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454) · [example.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-118) · [spng.h:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-484) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:484 (libspng: spng_get_ihdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-484) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454)


<a id="method-capi_cec89e3e64ed8afe"></a>
## `spng_get_image_limits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `width` | `@uint32_t` | Result location for the permitted image width limit. † |
| `height` | `@uint32_t` | Result location for the permitted image height limit. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_image_limits ( spng_ctx * ctx , uint32_t * width , uint32_t * height )
```

**Native result:** `int`.

**Call shape [`spng_get_image_limits`](../image.lm2#L67701):**

```lm2
image\libspng\spng_get_image_limits(input_ctx input_width input_height)
```

**C implementation:** [spng.c:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5150)

Source: [spng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-453) · [LMX adapter: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67692) · [spng.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-453) · [LMX adapter: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67692)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:453 (libspng: spng_get_image_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-453) · [LMX adapter: image.lm2:67692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67692)


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

Official extensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `offs` | `@struct_spng_offs` | Result storage for the image offset information. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

**Native result:** `int`.

**Call shape [`spng_get_offs`](../image.lm2#L67480):**

```lm2
image\libspng\spng_get_offs(input_ctx input_offs)
```

**C implementation:** [spng.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5586)

Source: [spng.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-502) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472) · [spng.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-503) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472) · [spng.h:503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-503) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:503 (libspng: spng_get_offs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-503) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472)


<a id="method-capi_628c2043a9864fdc"></a>
## `spng_get_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `option` | `enum_spng_option` | PNG processing option selected by its spng_option identifier. † |
| `value` | `@int` | Result location for the selected PNG processing option value. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_option ( spng_ctx * ctx , enum spng_option option , int * value )
```

**Native result:** `int`.

**Call shape [`spng_get_option`](../image.lm2#L67204):**

```lm2
image\libspng\spng_get_option(input_ctx input_option input_value)
```

**C implementation:** [spng.c:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5285)

Source: [spng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-461) · [LMX adapter: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67195) · [spng.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-461) · [LMX adapter: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67195)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:461 (libspng: spng_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-461) · [LMX adapter: image.lm2:67195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67195)


<a id="method-capi_517f16e65effa478"></a>
## `spng_get_phys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `phys` | `@struct_spng_phys` | Result storage for the pixel physical dimensions and units. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Call shape [`spng_get_phys`](../image.lm2#L67499):**

```lm2
image\libspng\spng_get_phys(input_ctx input_phys)
```

**C implementation:** [spng.c:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5526)

Source: [spng.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492) · [spng.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:497 (libspng: spng_get_phys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-497) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492)


<a id="method-capi_ea9cdf54a47dfa65"></a>
## `spng_get_plte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `plte` | `@struct_spng_plte` | Result storage for the PNG palette entries. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
       "filter method: %u\n"
       "interlace method: %u\n",
       ihdr.compression_method, ihdr.filter_method, ihdr.interlace_method);

struct spng_plte plte = {0};
ret = spng_get_plte(ctx, &plte);

if(ret && ret != SPNG_ECHUNKAVAIL)
{
    printf("spng_get_plte() error: %s\n", spng_strerror(ret));
    goto error;
}

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_get_plte`](../image.lm2#L67517):**

```lm2
image\libspng\spng_get_plte(input_ctx input_plte)
```

**C implementation:** [spng.c:5385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5385)

Source: [spng.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-485) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510) · [example.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-140) · [spng.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-485) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:485 (libspng: spng_get_plte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-485) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510)


<a id="method-capi_c452e85c0ac33785"></a>
## `spng_get_png_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `len` | `@size_t` | Result location for the length of the encoded PNG buffer. † |
| `error` | `@int` | Result location for the operation error code. † |

**LMX result type:** `@`.

```c
SPNG_API void * spng_get_png_buffer ( spng_ctx * ctx , size_t * len , int * error )
```

**Native result:** `void *`.

**Upstream usage excerpt:**

```c

size_t png_size;
void *png_buf = NULL;

/* Get the internal buffer of the finished PNG */
png_buf = spng_get_png_buffer(ctx, &png_size, &ret);

if(png_buf == NULL)
{
    printf("spng_get_png_buffer() error: %s\n", spng_strerror(ret));
}

/* User owns the buffer after a successful call */
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_get_png_buffer`](../image.lm2#L67311):**

```lm2
image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
```

**C implementation:** [spng.c:5113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5113)

Source: [spng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-450) · [LMX adapter: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67302) · [example.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-47) · [spng.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-450) · [LMX adapter: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:450 (libspng: spng_get_png_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-450) · [LMX adapter: image.lm2:67302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67302)


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

Encode/decode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `row_info` | `@struct_spng_row_info` | Result structure describing the current progressive image row and pass. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

struct spng_row_info row_info = {0};

do
{
    ret = spng_get_row_info(ctx, &row_info);
    if(ret) break;

    ret = spng_decode_row(ctx, image + row_info.row_num * image_width, image_width);
}
while(!ret);

if(ret != SPNG_EOI)
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_get_row_info`](../image.lm2#L67536):**

```lm2
image\libspng\spng_get_row_info(input_ctx input_row_info)
```

**C implementation:** [spng.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4009)

Source: [spng.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-473) · [LMX adapter: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67528) · [spng.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-474) · [LMX adapter: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67528) · [example.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-197) · [spng.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-474) · [LMX adapter: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67528)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:474 (libspng: spng_get_row_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-474) · [LMX adapter: image.lm2:67528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67528)


<a id="method-capi_f47f9d8011342bcc"></a>
## `spng_get_sbit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `sbit` | `@struct_spng_sbit` | Result storage for the significant bit counts for the color components. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Call shape [`spng_get_sbit`](../image.lm2#L67548):**

```lm2
image\libspng\spng_get_sbit(input_ctx input_sbit)
```

**C implementation:** [spng.c:5457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5457)

Source: [spng.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541) · [spng.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:492 (libspng: spng_get_sbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-492) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541)


<a id="method-capi_b2bc33c178583cec"></a>
## `spng_get_splt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `splt` | `@struct_spng_splt` | Result storage for the suggested PNG palettes. † |
| `n_splt` | `@uint32_t` | Number of entries in `splt`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t * n_splt )
```

**Native result:** `int`.

**Call shape [`spng_get_splt`](../image.lm2#L67568):**

```lm2
image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
```

**C implementation:** [spng.c:5535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5535)

Source: [spng.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67559) · [spng.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67559)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:498 (libspng: spng_get_splt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-498) · [LMX adapter: image.lm2:67559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67559)


<a id="method-capi_5d4f8083ddb456a8"></a>
## `spng_get_srgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `rendering_intent` | `@uint8_t` | Result location for the sRGB rendering intent. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_srgb ( spng_ctx * ctx , uint8_t * rendering_intent )
```

**Native result:** `int`.

**Call shape [`spng_get_srgb`](../image.lm2#L67713):**

```lm2
image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
```

**C implementation:** [spng.c:5466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5466)

Source: [spng.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67706) · [spng.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67706)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:493 (libspng: spng_get_srgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-493) · [LMX adapter: image.lm2:67706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67706)


<a id="method-capi_85d86ee91fa46533"></a>
## `spng_get_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `text` | `@struct_spng_text` | Result storage for the PNG textual metadata entries. † |
| `n_text` | `@uint32_t` | Number of entries in `text`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_text ( spng_ctx * ctx , struct spng_text * text , uint32_t * n_text )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
}

uint32_t n_text = 0;
struct spng_text *text = NULL;

ret = spng_get_text(ctx, NULL, &n_text);

if(ret == SPNG_ECHUNKAVAIL) /* No text chunks in file */
{
    ret = 0;
    goto no_text;
}

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_get_text`](../image.lm2#L67596):**

```lm2
image\libspng\spng_get_text(input_ctx input_text input_n_text)
```

**C implementation:** [spng.c:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5476)

Source: [spng.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67587) · [example.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-217) · [spng.h:494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67587)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:494 (libspng: spng_get_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-494) · [LMX adapter: image.lm2:67587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67587)


<a id="method-capi_43883c54941048ea"></a>
## `spng_get_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `time` | `@struct_spng_time` | Result storage for the PNG last-modification timestamp. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Call shape [`spng_get_time`](../image.lm2#L67622):**

```lm2
image\libspng\spng_get_time(input_ctx input_time)
```

**C implementation:** [spng.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5556)

Source: [spng.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615) · [spng.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:499 (libspng: spng_get_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-499) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615)


<a id="method-capi_63204cdff044708e"></a>
## `spng_get_trns`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `trns` | `@struct_spng_trns` | Result storage for the PNG transparency information. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Call shape [`spng_get_trns`](../image.lm2#L67640):**

```lm2
image\libspng\spng_get_trns(input_ctx input_trns)
```

**C implementation:** [spng.c:5394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5394)

Source: [spng.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633) · [spng.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:486 (libspng: spng_get_trns)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-486) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633)


<a id="method-capi_d605b95fb618cd95"></a>
## `spng_get_unknown_chunks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chunks` | `@struct_spng_unknown_chunk` | Result array for the retained unknown PNG chunks. † |
| `n_chunks` | `@uint32_t` | Number of entries in `chunks`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t * n_chunks )
```

**Native result:** `int`.

**Call shape [`spng_get_unknown_chunks`](../image.lm2#L67660):**

```lm2
image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

**C implementation:** [spng.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5565)

Source: [spng.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67651) · [spng.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67651)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:500 (libspng: spng_get_unknown_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-500) · [LMX adapter: image.lm2:67651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67651)


<a id="method-capi_20847bca5987fab3"></a>
## `spng_set_bkgd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `bkgd` | `@struct_spng_bkgd` | Input suggested PNG background color to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Call shape [`spng_set_bkgd`](../image.lm2#L67357):**

```lm2
image\libspng\spng_set_bkgd(input_ctx input_bkgd)
```

**C implementation:** [spng.c:5870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5870)

Source: [spng.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344) · [spng.h:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:518 (libspng: spng_set_bkgd)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-518) · [LMX adapter: image.lm2:67344](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67344)


<a id="method-capi_d165cf79c69697a7"></a>
## `spng_set_chrm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chrm` | `@struct_spng_chrm` | Input primary chromaticities and white point to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Call shape [`spng_set_chrm`](../image.lm2#L67375):**

```lm2
image\libspng\spng_set_chrm(input_ctx input_chrm)
```

**C implementation:** [spng.c:5671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5671)

Source: [spng.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362) · [spng.h:510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:510 (libspng: spng_set_chrm)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-510) · [LMX adapter: image.lm2:67362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67362)


<a id="method-capi_ea4af888dd2f8b7f"></a>
## `spng_set_chrm_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chrm_int` | `@struct_spng_chrm_int` | Input integer-scaled primary chromaticities and white point to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Call shape [`spng_set_chrm_int`](../image.lm2#L67395):**

```lm2
image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
```

**C implementation:** [spng.c:5696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5696)

Source: [spng.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380) · [spng.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:511 (libspng: spng_set_chrm_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-511) · [LMX adapter: image.lm2:67380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67380)


<a id="method-capi_c5cdda4b1ce8edfa"></a>
## `spng_set_chunk_limits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chunk_size` | `size_t` | New individual-chunk byte limit. † |
| `cache_size` | `size_t` | New total chunk-cache byte limit. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_chunk_limits ( spng_ctx * ctx , size_t chunk_size , size_t cache_size )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

/* Set memory usage limits for storing standard and unknown chunks,
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_set_chunk_limits`](../image.lm2#L67727):**

```lm2
image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

**C implementation:** [spng.c:5160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5160)

Source: [spng.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67718) · [example.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-112) · [spng.h:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67718)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:455 (libspng: spng_set_chunk_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-455) · [LMX adapter: image.lm2:67718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67718)


<a id="method-capi_3dbde7db46bafc02"></a>
## `spng_set_crc_action`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `critical` | `int` | Action taken when a critical chunk has a CRC error. † |
| `ancillary` | `int` | Action taken when a ancillary chunk has a CRC error. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_crc_action ( spng_ctx * ctx , int critical , int ancillary )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    printf("spng_ctx_new() failed\n");
    goto error;
}

/* Ignore and don't calculate chunk CRC's */
spng_set_crc_action(ctx, SPNG_CRC_USE, SPNG_CRC_USE);

/* Set memory usage limits for storing standard and unknown chunks,
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_set_crc_action`](../image.lm2#L67218):**

```lm2
image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
```

**C implementation:** [spng.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5182)

Source: [spng.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-458) · [LMX adapter: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67209) · [example.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-107) · [spng.h:458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-458) · [LMX adapter: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67209)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:458 (libspng: spng_set_crc_action)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-458) · [LMX adapter: image.lm2:67209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67209)


<a id="method-capi_ef6e8b6578d40e63"></a>
## `spng_set_exif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `exif` | `@struct_spng_exif` | Input Exif metadata to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Call shape [`spng_set_exif`](../image.lm2#L67413):**

```lm2
image\libspng\spng_set_exif(input_ctx input_exif)
```

**C implementation:** [spng.c:6025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6025)

Source: [spng.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400) · [spng.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:527 (libspng: spng_set_exif)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-527) · [LMX adapter: image.lm2:67400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67400)


<a id="method-capi_872c65ae304a9c91"></a>
## `spng_set_gama`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `gamma` | `double` | Image gamma value stored in the PNG metadata. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_gama ( spng_ctx * ctx , double gamma )
```

**Native result:** `int`.

**Call shape [`spng_set_gama`](../image.lm2#L67176):**

```lm2
image\libspng\spng_set_gama(input_ctx input_gamma)
```

**C implementation:** [spng.c:5710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5710)

Source: [spng.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67169) · [spng.h:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:512 (libspng: spng_set_gama)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-512) · [LMX adapter: image.lm2:67169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67169)


<a id="method-capi_76554bfab8ea74de"></a>
## `spng_set_gama_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `gamma` | `uint32_t` | Image gamma value stored in the PNG metadata. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_gama_int ( spng_ctx * ctx , uint32_t gamma )
```

**Native result:** `int`.

**Call shape [`spng_set_gama_int`](../image.lm2#L67739):**

```lm2
image\libspng\spng_set_gama_int(input_ctx input_gamma)
```

**C implementation:** [spng.c:5727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5727)

Source: [spng.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67732) · [spng.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67732)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:513 (libspng: spng_set_gama_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-513) · [LMX adapter: image.lm2:67732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67732)


<a id="method-capi_432676ad50ad00a4"></a>
## `spng_set_hist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `hist` | `@struct_spng_hist` | Input PNG palette-use histogram to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Call shape [`spng_set_hist`](../image.lm2#L67431):**

```lm2
image\libspng\spng_set_hist(input_ctx input_hist)
```

**C implementation:** [spng.c:5900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5900)

Source: [spng.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418) · [spng.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:519 (libspng: spng_set_hist)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-519) · [LMX adapter: image.lm2:67418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67418)


<a id="method-capi_4ad1202d5dfc8748"></a>
## `spng_set_iccp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `iccp` | `@struct_spng_iccp` | Input embedded ICC color profile to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Call shape [`spng_set_iccp`](../image.lm2#L67449):**

```lm2
image\libspng\spng_set_iccp(input_ctx input_iccp)
```

**C implementation:** [spng.c:5742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5742)

Source: [spng.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436) · [spng.h:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:514 (libspng: spng_set_iccp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-514) · [LMX adapter: image.lm2:67436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67436)


<a id="method-capi_f0c3d40e83d63d10"></a>
## `spng_set_ihdr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `ihdr` | `@struct_spng_ihdr` | Input PNG image-header fields to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_ihdr ( spng_ctx * ctx , struct spng_ihdr * ihdr )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
ihdr.height = height;
ihdr.color_type = color_type;
ihdr.bit_depth = bit_depth;
/* Valid color type, bit depth combinations: https://www.w3.org/TR/2003/REC-PNG-20031110/#table111 */

spng_set_ihdr(ctx, &ihdr);

/* When encoding fmt is the source format */
/* SPNG_FMT_PNG is a special value that matches the format in ihdr */
fmt = SPNG_FMT_PNG;

/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_set_ihdr`](../image.lm2#L67467):**

```lm2
image\libspng\spng_set_ihdr(input_ctx input_ihdr)
```

**C implementation:** [spng.c:5604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5604)

Source: [spng.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-507) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454) · [example.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-28) · [spng.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-507) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:507 (libspng: spng_set_ihdr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-507) · [LMX adapter: image.lm2:67454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67454)


<a id="method-capi_cce390d3e476e845"></a>
## `spng_set_image_limits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `width` | `uint32_t` | Maximum permitted image width. † |
| `height` | `uint32_t` | Maximum permitted image height. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_image_limits ( spng_ctx * ctx , uint32_t width , uint32_t height )
```

**Native result:** `int`.

**Call shape [`spng_set_image_limits`](../image.lm2#L67753):**

```lm2
image\libspng\spng_set_image_limits(input_ctx input_width input_height)
```

**C implementation:** [spng.c:5138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5138)

Source: [spng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-452) · [LMX adapter: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67744) · [spng.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-452) · [LMX adapter: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67744)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:452 (libspng: spng_set_image_limits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-452) · [LMX adapter: image.lm2:67744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67744)


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

Official extensions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `offs` | `@struct_spng_offs` | Input image offset information to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

**Native result:** `int`.

**Call shape [`spng_set_offs`](../image.lm2#L67487):**

```lm2
image\libspng\spng_set_offs(input_ctx input_offs)
```

**C implementation:** [spng.c:6011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6011)

Source: [spng.h:525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-525) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472) · [spng.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-526) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472) · [spng.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-526) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:526 (libspng: spng_set_offs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-526) · [LMX adapter: image.lm2:67472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67472)


<a id="method-capi_9f4f202d67e4017f"></a>
## `spng_set_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `option` | `enum_spng_option` | PNG processing option selected by its spng_option identifier. † |
| `value` | `int` | New value of the selected PNG processing option. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_option ( spng_ctx * ctx , enum spng_option option , int value )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/* Creating an encoder context requires a flag */
ctx = spng_ctx_new(SPNG_CTX_ENCODER);

/* Encode to internal buffer managed by the library */
spng_set_option(ctx, SPNG_ENCODE_TO_BUFFER, 1);

/* Alternatively you can set an output FILE* or stream with spng_set_png_file() or spng_set_png_stream() */

/* Set image properties, this determines the destination image format */
ihdr.width = width;
ihdr.height = height;
ihdr.color_type = color_type;
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_set_option`](../image.lm2#L67190):**

```lm2
image\libspng\spng_set_option(input_ctx input_option input_value)
```

**C implementation:** [spng.c:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5198)

Source: [spng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-460) · [LMX adapter: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67181) · [example.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-17) · [spng.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-460) · [LMX adapter: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:460 (libspng: spng_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-460) · [LMX adapter: image.lm2:67181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67181)


<a id="method-capi_bb795d9db1b20869"></a>
## `spng_set_phys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `phys` | `@struct_spng_phys` | Input pixel physical dimensions and units to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Call shape [`spng_set_phys`](../image.lm2#L67505):**

```lm2
image\libspng\spng_set_phys(input_ctx input_phys)
```

**C implementation:** [spng.c:5914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5914)

Source: [spng.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492) · [spng.h:520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:520 (libspng: spng_set_phys)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-520) · [LMX adapter: image.lm2:67492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67492)


<a id="method-capi_67e9e850aeea4636"></a>
## `spng_set_plte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `plte` | `@struct_spng_plte` | Input PNG palette entries to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Native result:** `int`.

**Call shape [`spng_set_plte`](../image.lm2#L67523):**

```lm2
image\libspng\spng_set_plte(input_ctx input_plte)
```

**C implementation:** [spng.c:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5621)

Source: [spng.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-508) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510) · [spng.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-508) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:508 (libspng: spng_set_plte)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-508) · [LMX adapter: image.lm2:67510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67510)


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `buf` | `const: @` | Encoded PNG input byte buffer. † |
| `size` | `size_t` | Size of the PNG input buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Native result:** `int`.

**Call shape [`spng_set_png_buffer`](../image.lm2#L67118):**

```lm2
image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
```

**C implementation:** [spng.c:5048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5048)

Source: [spng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-446) · [LMX adapter: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67109) · [spng.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-446) · [LMX adapter: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:446 (libspng: spng_set_png_buffer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-446) · [LMX adapter: image.lm2:67109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67109)


<a id="method-capi_134d31867d5e71c0"></a>
## `spng_set_png_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `file` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_png_file ( spng_ctx * ctx , FILE * file )
```

**Native result:** `int`.

**Upstream usage excerpt:**

```c
   this is important when reading untrusted files! */
size_t limit = 1024 * 1024 * 64;
spng_set_chunk_limits(ctx, limit, limit);

/* Set source PNG */
spng_set_png_file(ctx, png); /* or _buffer(), _stream() */

struct spng_ihdr ihdr;
ret = spng_get_ihdr(ctx, &ihdr);

if(ret)
{
    printf("spng_get_ihdr() error: %s\n", spng_strerror(ret));
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_set_png_file`](../image.lm2#L67244):**

```lm2
image\libspng\spng_set_png_file(input_ctx input_file)
```

**C implementation:** [spng.c:5104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5104)

Source: [spng.h:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-448) · [LMX adapter: image.lm2:67237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67237) · [example.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-115)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:448 (libspng: spng_set_png_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-448) · [LMX adapter: image.lm2:67237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67237)


<a id="method-capi_e907cbd398cc104f"></a>
## `spng_set_png_stream`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `rw_func` | `@spng_rw_fn` | Stream callback for PNG input or output. † |
| `user` | `@` | User context passed to the PNG stream callback. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_png_stream ( spng_ctx * ctx , spng_rw_fn * rw_func , void * user )
```

**Native result:** `int`.

**Call shape [`spng_set_png_stream`](../image.lm2#L67339):**

```lm2
image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
```

**C implementation:** [spng.c:5068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5068)

Source: [spng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-447) · [LMX adapter: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67330) · [spng.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-447) · [LMX adapter: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67330)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:447 (libspng: spng_set_png_stream)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-447) · [LMX adapter: image.lm2:67330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67330)


<a id="method-capi_8f430d3fee5d574c"></a>
## `spng_set_sbit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `sbit` | `@struct_spng_sbit` | Input significant bit counts for the color components to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Call shape [`spng_set_sbit`](../image.lm2#L67554):**

```lm2
image\libspng\spng_set_sbit(input_ctx input_sbit)
```

**C implementation:** [spng.c:5760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5760)

Source: [spng.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541) · [spng.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:515 (libspng: spng_set_sbit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-515) · [LMX adapter: image.lm2:67541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67541)


<a id="method-capi_4e4b724b67114884"></a>
## `spng_set_splt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `splt` | `@struct_spng_splt` | Input suggested PNG palettes to attach to the PNG context. † |
| `n_splt` | `uint32_t` | Number of entries in `splt`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t n_splt )
```

**Native result:** `int`.

**Call shape [`spng_set_splt`](../image.lm2#L67582):**

```lm2
image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
```

**C implementation:** [spng.c:5928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5928)

Source: [spng.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67573) · [spng.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67573)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:521 (libspng: spng_set_splt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-521) · [LMX adapter: image.lm2:67573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67573)


<a id="method-capi_584d1d5b95625ef9"></a>
## `spng_set_srgb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `rendering_intent` | `uint8_t` | sRGB rendering intent to store. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_srgb ( spng_ctx * ctx , uint8_t rendering_intent )
```

**Native result:** `int`.

**Call shape [`spng_set_srgb`](../image.lm2#L67765):**

```lm2
image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
```

**C implementation:** [spng.c:5776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5776)

Source: [spng.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67758) · [spng.h:516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67758)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:516 (libspng: spng_set_srgb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-516) · [LMX adapter: image.lm2:67758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67758)


<a id="method-capi_4bce1856987fa2fe"></a>
## `spng_set_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `text` | `@struct_spng_text` | Input PNG textual metadata entries to attach to the PNG context. † |
| `n_text` | `uint32_t` | Number of entries in `text`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_text ( spng_ctx * ctx , struct spng_text * text , uint32_t n_text )
```

**Native result:** `int`.

**Call shape [`spng_set_text`](../image.lm2#L67610):**

```lm2
image\libspng\spng_set_text(input_ctx input_text input_n_text)
```

**C implementation:** [spng.c:5790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5790)

Source: [spng.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67601) · [spng.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67601)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:517 (libspng: spng_set_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-517) · [LMX adapter: image.lm2:67601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67601)


<a id="method-capi_0561429a0da53c52"></a>
## `spng_set_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `time` | `@struct_spng_time` | Input PNG last-modification timestamp to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Call shape [`spng_set_time`](../image.lm2#L67628):**

```lm2
image\libspng\spng_set_time(input_ctx input_time)
```

**C implementation:** [spng.c:5958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5958)

Source: [spng.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615) · [spng.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:522 (libspng: spng_set_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-522) · [LMX adapter: image.lm2:67615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67615)


<a id="method-capi_68a86cf2ff716256"></a>
## `spng_set_trns`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `trns` | `@struct_spng_trns` | Input PNG transparency information to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Call shape [`spng_set_trns`](../image.lm2#L67646):**

```lm2
image\libspng\spng_set_trns(input_ctx input_trns)
```

**C implementation:** [spng.c:5639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5639)

Source: [spng.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633) · [spng.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:509 (libspng: spng_set_trns)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-509) · [LMX adapter: image.lm2:67633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67633)


<a id="method-capi_b1772870dbe4b966"></a>
## `spng_set_unknown_chunks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `chunks` | `@struct_spng_unknown_chunk` | Unknown ancillary PNG chunks to preserve or write. † |
| `n_chunks` | `uint32_t` | Number of entries in `chunks`. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t n_chunks )
```

**Native result:** `int`.

**Call shape [`spng_set_unknown_chunks`](../image.lm2#L67674):**

```lm2
image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

**C implementation:** [spng.c:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5972)

Source: [spng.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67665) · [spng.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67665)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:523 (libspng: spng_set_unknown_chunks)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-523) · [LMX adapter: image.lm2:67665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67665)


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | libspng error code to describe. † |

**LMX result type:** `const: @char`.

```c
SPNG_API const char * spng_strerror ( int err )
```

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c
/* SPNG_ENCODE_FINALIZE will finalize the PNG with the end-of-file marker */
ret = spng_encode_image(ctx, image, length, fmt, SPNG_ENCODE_FINALIZE);

if(ret)
{
    printf("spng_encode_image() error: %s\n", spng_strerror(ret));
    goto encode_error;
}

size_t png_size;
void *png_buf = NULL;

/* Get the internal buffer of the finished PNG */
```

Supply a PNG image. Example license — BSD-2-Clause.

**Call shape [`spng_strerror`](../image.lm2#L67095):**

```lm2
image\libspng\spng_strerror(input_err)
```

<a id="worked-capi_62a2bb3ea6e3219e"></a>
**LMX example · `spng_strerror`**

Save the address returned by `spng_strerror` and check it before accessing the data.

```lm2
const: @char: address := image\libspng\spng_strerror(err)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [spng.c:6041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6041)

Source: [spng.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-530) · [LMX adapter: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67090) · [example.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibspng%2Fexamples%2Fexample.c&lang=en#line-39) · [spng.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-530) · [LMX adapter: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67090)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:530 (libspng: spng_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-530) · [LMX adapter: image.lm2:67090](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67090)


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
SPNG_API const char * spng_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`spng_version_string`](../image.lm2#L67786):**

```lm2
image\libspng\spng_version_string()
```

**C implementation:** [spng.c:6137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6137)

Source: [spng.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-531) · [LMX adapter: image.lm2:67781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67781)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [C source: spng.h:531 (libspng: spng_version_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.h&lang=en#line-531) · [LMX adapter: image.lm2:67781](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-67781)
