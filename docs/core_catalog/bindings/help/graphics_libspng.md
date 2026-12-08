# graphics:libspng — method reference

Pinned source version: `v0.7.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_ctx_free`](../image.lm2#L68317):**

```lm2
image\libspng\spng_ctx_free(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4949)

Source: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_free](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_ctx_new`](../image.lm2#L67615):**

```lm2
image\libspng\spng_ctx_new(input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4878)

Source: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14) · [spng.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L442)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_new](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442)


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

**Call shape [`spng_ctx_new2`](../image.lm2#L68285):**

```lm2
image\libspng\spng_ctx_new2(input_alloc input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4891)

Source: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443) · [spng.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_ctx_new2](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)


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

**Call shape [`spng_decode_chunks`](../image.lm2#L68304):**

```lm2
image\libspng\spng_decode_chunks(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:3608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3608)

Source: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_decode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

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

Decode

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_decode_image`](../image.lm2#L67796):**

```lm2
image\libspng\spng_decode_image(input_ctx input_out input_len input_fmt input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:3618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3618)

Source: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466) · [example.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L182) · [spng.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L466)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_decode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_decode_row`](../image.lm2#L67769):**

```lm2
image\libspng\spng_decode_row(input_ctx input_out input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3551)

Source: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200) · [spng.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L470)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_decode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470)


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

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

Progressive decode

**Native result:** `int`.

**Call shape [`spng_decode_scanline`](../image.lm2#L67777):**

```lm2
image\libspng\spng_decode_scanline(input_ctx input_out input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-3289)

Source: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469) · [spng.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L469)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_decode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_decoded_image_size`](../image.lm2#L67743):**

```lm2
image\libspng\spng_decoded_image_size(input_ctx input_fmt input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5360)

Source: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163) · [spng.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_decoded_image_size](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463)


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

**Call shape [`spng_encode_chunks`](../image.lm2#L68309):**

```lm2
image\libspng\spng_encode_chunks(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4703)

Source: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `img` | `const_void_ptr` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |
| `fmt` | `int` | Format of the supplied raw pixels. † |
| `flags` | `int` | Flags controlling PNG encoding and finalization. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_image ( spng_ctx * ctx , const void * img , size_t len , int fmt , int flags )
```

Encode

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_encode_image`](../image.lm2#L67675):**

```lm2
image\libspng\spng_encode_image(input_ctx input_img input_len input_fmt input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4737)

Source: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477) · [example.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L35) · [spng.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L477)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_image](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `row` | `const_void_ptr` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Native result:** `int`.

**Call shape [`spng_encode_row`](../image.lm2#L67642):**

```lm2
image\libspng\spng_encode_row(input_ctx input_row input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4694)

Source: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481) · [spng.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L481)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_row](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `scanline` | `const_void_ptr` | Raw image, row or scanline pixels to encode. † |
| `len` | `size_t` | Length of the supplied raw pixel buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

Progressive encode

**Native result:** `int`.

**Call shape [`spng_encode_scanline`](../image.lm2#L67656):**

```lm2
image\libspng\spng_encode_scanline(input_ctx input_scanline input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4685)

Source: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480) · [spng.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_encode_scanline](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)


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

**Call shape [`spng_get_bkgd`](../image.lm2#L67862):**

```lm2
image\libspng\spng_get_bkgd(input_ctx input_bkgd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5508)

Source: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495) · [spng.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)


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

**Call shape [`spng_get_chrm`](../image.lm2#L67880):**

```lm2
image\libspng\spng_get_chrm(input_ctx input_chrm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5403)

Source: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487) · [spng.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L487)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)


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

**Call shape [`spng_get_chrm_int`](../image.lm2#L67898):**

```lm2
image\libspng\spng_get_chrm_int(input_ctx input_chrm_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5419)

Source: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488) · [spng.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L488)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)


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

**Call shape [`spng_get_chunk_limits`](../image.lm2#L67836):**

```lm2
image\libspng\spng_get_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5171)

Source: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456) · [spng.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L456)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)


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

**Call shape [`spng_get_exif`](../image.lm2#L67916):**

```lm2
image\libspng\spng_get_exif(input_ctx input_exif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5595)

Source: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504) · [spng.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L504)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)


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

**Call shape [`spng_get_gama`](../image.lm2#L67808):**

```lm2
image\libspng\spng_get_gama(input_ctx input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5428)

Source: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489) · [spng.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L489)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)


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

**Call shape [`spng_get_gama_int`](../image.lm2#L68195):**

```lm2
image\libspng\spng_get_gama_int(input_ctx input_gama_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5438)

Source: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490) · [spng.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L490)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)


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

**Call shape [`spng_get_hist`](../image.lm2#L67934):**

```lm2
image\libspng\spng_get_hist(input_ctx input_hist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5517)

Source: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496) · [spng.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L496)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)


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

**Call shape [`spng_get_iccp`](../image.lm2#L67952):**

```lm2
image\libspng\spng_get_iccp(input_ctx input_iccp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5448)

Source: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491) · [spng.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L491)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_get_ihdr`](../image.lm2#L67970):**

```lm2
image\libspng\spng_get_ihdr(input_ctx input_ihdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5373)

Source: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118) · [spng.h:484](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L484)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484)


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

**Call shape [`spng_get_image_limits`](../image.lm2#L68209):**

```lm2
image\libspng\spng_get_image_limits(input_ctx input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5150)

Source: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453) · [spng.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `offs` | `@struct_spng_offs` | Result storage for the image offset information. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Official extensions

**Native result:** `int`.

**Call shape [`spng_get_offs`](../image.lm2#L67989):**

```lm2
image\libspng\spng_get_offs(input_ctx input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5586)

Source: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503) · [spng.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)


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

**Call shape [`spng_get_option`](../image.lm2#L67715):**

```lm2
image\libspng\spng_get_option(input_ctx input_option input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5285)

Source: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461) · [spng.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L461)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)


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

**Call shape [`spng_get_phys`](../image.lm2#L68008):**

```lm2
image\libspng\spng_get_phys(input_ctx input_phys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5526)

Source: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497) · [spng.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L497)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_get_plte`](../image.lm2#L68026):**

```lm2
image\libspng\spng_get_plte(input_ctx input_plte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5385)

Source: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140) · [spng.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L485)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_get_png_buffer`](../image.lm2#L67822):**

```lm2
image\libspng\spng_get_png_buffer(input_ctx input_len input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5113)

Source: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47) · [spng.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450)


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `row_info` | `@struct_spng_row_info` | Result structure describing the current progressive image row and pass. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_get_row_info ( spng_ctx * ctx , struct spng_row_info * row_info )
```

Encode/decode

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_get_row_info`](../image.lm2#L68045):**

```lm2
image\libspng\spng_get_row_info(input_ctx input_row_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:4009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-4009)

Source: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474) · [example.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L197) · [spng.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L474)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_row_info](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474)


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

**Call shape [`spng_get_sbit`](../image.lm2#L68057):**

```lm2
image\libspng\spng_get_sbit(input_ctx input_sbit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5457)

Source: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492) · [spng.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)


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

**Call shape [`spng_get_splt`](../image.lm2#L68077):**

```lm2
image\libspng\spng_get_splt(input_ctx input_splt input_n_splt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5535)

Source: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498) · [spng.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L498)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)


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

**Call shape [`spng_get_srgb`](../image.lm2#L68221):**

```lm2
image\libspng\spng_get_srgb(input_ctx input_rendering_intent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5466)

Source: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493) · [spng.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L493)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_get_text`](../image.lm2#L68105):**

```lm2
image\libspng\spng_get_text(input_ctx input_text input_n_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5476)

Source: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217) · [spng.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L494)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494)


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

**Call shape [`spng_get_time`](../image.lm2#L68131):**

```lm2
image\libspng\spng_get_time(input_ctx input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5556)

Source: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499) · [spng.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L499)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)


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

**Call shape [`spng_get_trns`](../image.lm2#L68149):**

```lm2
image\libspng\spng_get_trns(input_ctx input_trns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5394)

Source: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486) · [spng.h:486](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)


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

**Call shape [`spng_get_unknown_chunks`](../image.lm2#L68169):**

```lm2
image\libspng\spng_get_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5565)

Source: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500) · [spng.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L500)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_get_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)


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

**Call shape [`spng_set_bkgd`](../image.lm2#L67868):**

```lm2
image\libspng\spng_set_bkgd(input_ctx input_bkgd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5870)

Source: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518) · [spng.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L518)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_bkgd](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)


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

**Call shape [`spng_set_chrm`](../image.lm2#L67886):**

```lm2
image\libspng\spng_set_chrm(input_ctx input_chrm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5671)

Source: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510) · [spng.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L510)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chrm](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)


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

**Call shape [`spng_set_chrm_int`](../image.lm2#L67904):**

```lm2
image\libspng\spng_set_chrm_int(input_ctx input_chrm_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5696)

Source: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511) · [spng.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L511)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chrm_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_set_chunk_limits`](../image.lm2#L68235):**

```lm2
image\libspng\spng_set_chunk_limits(input_ctx input_chunk_size input_cache_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5160)

Source: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112) · [spng.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L455)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_chunk_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_set_crc_action`](../image.lm2#L67729):**

```lm2
image\libspng\spng_set_crc_action(input_ctx input_critical input_ancillary)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5182)

Source: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107) · [spng.h:458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L458)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_crc_action](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458)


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

**Call shape [`spng_set_exif`](../image.lm2#L67922):**

```lm2
image\libspng\spng_set_exif(input_ctx input_exif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:6025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6025)

Source: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527) · [spng.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L527)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_exif](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)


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

**Call shape [`spng_set_gama`](../image.lm2#L67687):**

```lm2
image\libspng\spng_set_gama(input_ctx input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5710)

Source: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512) · [spng.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L512)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_gama](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)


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

**Call shape [`spng_set_gama_int`](../image.lm2#L68247):**

```lm2
image\libspng\spng_set_gama_int(input_ctx input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5727)

Source: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513) · [spng.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L513)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_gama_int](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)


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

**Call shape [`spng_set_hist`](../image.lm2#L67940):**

```lm2
image\libspng\spng_set_hist(input_ctx input_hist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5900)

Source: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519) · [spng.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L519)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_hist](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)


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

**Call shape [`spng_set_iccp`](../image.lm2#L67958):**

```lm2
image\libspng\spng_set_iccp(input_ctx input_iccp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5742)

Source: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514) · [spng.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L514)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_iccp](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_set_ihdr`](../image.lm2#L67976):**

```lm2
image\libspng\spng_set_ihdr(input_ctx input_ihdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5604)

Source: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28) · [spng.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L507)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_ihdr](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507)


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

**Call shape [`spng_set_image_limits`](../image.lm2#L68261):**

```lm2
image\libspng\spng_set_image_limits(input_ctx input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5138)

Source: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452) · [spng.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L452)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_image_limits](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `offs` | `@struct_spng_offs` | Input image offset information to attach to the PNG context. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Official extensions

**Native result:** `int`.

**Call shape [`spng_set_offs`](../image.lm2#L67996):**

```lm2
image\libspng\spng_set_offs(input_ctx input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:6011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6011)

Source: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526) · [spng.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_offs](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_set_option`](../image.lm2#L67701):**

```lm2
image\libspng\spng_set_option(input_ctx input_option input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5198)

Source: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17) · [spng.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_option](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460)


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

**Call shape [`spng_set_phys`](../image.lm2#L68014):**

```lm2
image\libspng\spng_set_phys(input_ctx input_phys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5914)

Source: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520) · [spng.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L520)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_phys](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)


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

**Call shape [`spng_set_plte`](../image.lm2#L68032):**

```lm2
image\libspng\spng_set_plte(input_ctx input_plte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5621)

Source: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508) · [spng.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_plte](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@spng_ctx` | PNG codec context used to read or write an image. † |
| `buf` | `const_void_ptr` | Encoded PNG input byte buffer. † |
| `size` | `size_t` | Size of the PNG input buffer in bytes. † |

**LMX result type:** `int`.

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Native result:** `int`.

**Call shape [`spng_set_png_buffer`](../image.lm2#L67629):**

```lm2
image\libspng\spng_set_png_buffer(input_ctx input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5048)

Source: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446) · [spng.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_buffer](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_set_png_file`](../image.lm2#L67755):**

```lm2
image\libspng\spng_set_png_file(input_ctx input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5104)

Source: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_file](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448)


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

**Call shape [`spng_set_png_stream`](../image.lm2#L67850):**

```lm2
image\libspng\spng_set_png_stream(input_ctx input_rw_func input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5068)

Source: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447) · [spng.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L447)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_png_stream](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)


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

**Call shape [`spng_set_sbit`](../image.lm2#L68063):**

```lm2
image\libspng\spng_set_sbit(input_ctx input_sbit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5760)

Source: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515) · [spng.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L515)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_sbit](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)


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

**Call shape [`spng_set_splt`](../image.lm2#L68091):**

```lm2
image\libspng\spng_set_splt(input_ctx input_splt input_n_splt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5928)

Source: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521) · [spng.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L521)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_splt](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)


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

**Call shape [`spng_set_srgb`](../image.lm2#L68273):**

```lm2
image\libspng\spng_set_srgb(input_ctx input_rendering_intent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5776)

Source: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516) · [spng.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L516)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_srgb](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)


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

**Call shape [`spng_set_text`](../image.lm2#L68119):**

```lm2
image\libspng\spng_set_text(input_ctx input_text input_n_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5790)

Source: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517) · [spng.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L517)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_text](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)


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

**Call shape [`spng_set_time`](../image.lm2#L68137):**

```lm2
image\libspng\spng_set_time(input_ctx input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5958)

Source: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522) · [spng.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L522)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_time](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)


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

**Call shape [`spng_set_trns`](../image.lm2#L68155):**

```lm2
image\libspng\spng_set_trns(input_ctx input_trns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5639)

Source: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509) · [spng.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L509)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_trns](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)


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

**Call shape [`spng_set_unknown_chunks`](../image.lm2#L68183):**

```lm2
image\libspng\spng_set_unknown_chunks(input_ctx input_chunks input_n_chunks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-5972)

Source: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523) · [spng.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L523)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_set_unknown_chunks](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `int` | libspng error code to describe. † |

**LMX result type:** `const_char_ptr`.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: PNG-файл пользователя.

**Call shape [`spng_strerror`](../image.lm2#L67606):**

```lm2
image\libspng\spng_strerror(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [spng.c:6041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6041)

Source: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39) · [spng.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libspng/spng/spng.h#L530)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_strerror](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530)


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
SPNG_API const char * spng_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`spng_version_string`](../image.lm2#L68294):**

```lm2
image\libspng\spng_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [spng.c:6137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibspng%2Fspng%2Fspng.c&lang=en#line-6137)

Source: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: libspng: spng_version_string](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)
