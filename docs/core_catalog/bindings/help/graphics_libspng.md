# graphics:libspng — method reference

Pinned source version: `v0.7.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_c6d7dccb26ef706d"></a>
## `spng_ctx_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_ctx_free(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:444](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L444) · [example.c:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_392bf2aedb4d1f23"></a>
## `spng_ctx_new`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flags` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_ctx_new(flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:442](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L442) · [example.c:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L14)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_88061e21f91406c0"></a>
## `spng_ctx_new2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `alloc` | `struct spng_alloc *` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

```c
SPNG_API spng_ctx * spng_ctx_new2 ( struct spng_alloc * alloc , int flags )
```

**Native result:** `spng_ctx *`.

**Call shape:**

```lm2
image\libspng\spng_ctx_new2(alloc := input_alloc; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:443](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L443)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8713fcb90bc83a7c"></a>
## `spng_decode_chunks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_decode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_decode_chunks(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:471](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L471)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff43f251bf1564b7"></a>
## `spng_decode_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `out` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_decode_image(ctx := input_ctx; out := input_out; len := input_len; fmt := input_fmt; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:465](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L465) · [spng.h:466](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L466) · [example.c:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L182)


<a id="method-capi_9b1d4c0ba9c35ee1"></a>
## `spng_decode_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `out` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_decode_row(ctx := input_ctx; out := input_out; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:470](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L470) · [example.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L200)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec227e9e25325ecb"></a>
## `spng_decode_scanline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `out` | `void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_decode_scanline ( spng_ctx * ctx , void * out , size_t len )
```

Progressive decode

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_decode_scanline(ctx := input_ctx; out := input_out; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:468](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L468) · [spng.h:469](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L469)


<a id="method-capi_990f3d70ee3bd816"></a>
## `spng_decoded_image_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |
| `len` | `size_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_decoded_image_size(ctx := input_ctx; fmt := input_fmt; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:463](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L463) · [example.c:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e8f0e78507f64cd6"></a>
## `spng_encode_chunks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_encode_chunks ( spng_ctx * ctx )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_encode_chunks(ctx := input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:482](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L482)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07743c075eb49b7e"></a>
## `spng_encode_image`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `img` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `fmt` | `int` | Parameter of the source C declaration. |
| `flags` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_encode_image(ctx := input_ctx; img := input_img; len := input_len; fmt := input_fmt; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:476](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L476) · [spng.h:477](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L477) · [example.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L35)


<a id="method-capi_05ef9982c7700f1a"></a>
## `spng_encode_row`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `row` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_encode_row ( spng_ctx * ctx , const void * row , size_t len )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_encode_row(ctx := input_ctx; row := input_row; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:481](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L481)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_200cb244074c7024"></a>
## `spng_encode_scanline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `scanline` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_encode_scanline ( spng_ctx * ctx , const void * scanline , size_t len )
```

Progressive encode

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_encode_scanline(ctx := input_ctx; scanline := input_scanline; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:479](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L479) · [spng.h:480](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L480)


<a id="method-capi_6fb9848c8f91d4d8"></a>
## `spng_get_bkgd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `bkgd` | `struct spng_bkgd *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_bkgd(ctx := input_ctx; bkgd := input_bkgd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:495](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L495)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_deaede90f813cb30"></a>
## `spng_get_chrm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chrm` | `struct spng_chrm *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_chrm(ctx := input_ctx; chrm := input_chrm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:487](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L487)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d63205329bc59ec6"></a>
## `spng_get_chrm_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chrm_int` | `struct spng_chrm_int *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_chrm_int(ctx := input_ctx; chrm_int := input_chrm_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:488](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_320bdd9d66326134"></a>
## `spng_get_chunk_limits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chunk_size` | `size_t *` | Parameter of the source C declaration. |
| `cache_size` | `size_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_chunk_limits ( spng_ctx * ctx , size_t * chunk_size , size_t * cache_size )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_chunk_limits(ctx := input_ctx; chunk_size := input_chunk_size; cache_size := input_cache_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:456](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L456)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_933bb68d5148cb4a"></a>
## `spng_get_exif`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `exif` | `struct spng_exif *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_exif(ctx := input_ctx; exif := input_exif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:504](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L504)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eee11fabec716af0"></a>
## `spng_get_gama`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `gamma` | `double *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_gama ( spng_ctx * ctx , double * gamma )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_gama(ctx := input_ctx; gamma := input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:489](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L489)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5d0a2e23610f60c"></a>
## `spng_get_gama_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `gama_int` | `uint32_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_gama_int ( spng_ctx * ctx , uint32_t * gama_int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_gama_int(ctx := input_ctx; gama_int := input_gama_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:490](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L490)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd6e764b40429fae"></a>
## `spng_get_hist`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `hist` | `struct spng_hist *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_hist(ctx := input_ctx; hist := input_hist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:496](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L496)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9cc24b9f62e4ac59"></a>
## `spng_get_iccp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `iccp` | `struct spng_iccp *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_iccp(ctx := input_ctx; iccp := input_iccp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:491](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4a54a57ee691bae0"></a>
## `spng_get_ihdr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `ihdr` | `struct spng_ihdr *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_get_ihdr(ctx := input_ctx; ihdr := input_ihdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:484](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L484) · [example.c:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cec89e3e64ed8afe"></a>
## `spng_get_image_limits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `width` | `uint32_t *` | Parameter of the source C declaration. |
| `height` | `uint32_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_image_limits ( spng_ctx * ctx , uint32_t * width , uint32_t * height )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_image_limits(ctx := input_ctx; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:453](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L453)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4215e13185174e81"></a>
## `spng_get_offs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `offs` | `struct spng_offs *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Official extensions

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_offs(ctx := input_ctx; offs := input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:502](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L502) · [spng.h:503](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L503)


<a id="method-capi_628c2043a9864fdc"></a>
## `spng_get_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `option` | `enum spng_option` | Parameter of the source C declaration. |
| `value` | `int *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_option ( spng_ctx * ctx , enum spng_option option , int * value )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_option(ctx := input_ctx; option := input_option; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:461](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L461)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_517f16e65effa478"></a>
## `spng_get_phys`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `phys` | `struct spng_phys *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_phys(ctx := input_ctx; phys := input_phys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:497](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea9cdf54a47dfa65"></a>
## `spng_get_plte`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `plte` | `struct spng_plte *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_get_plte(ctx := input_ctx; plte := input_plte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:485](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L485) · [example.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L140)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c452e85c0ac33785"></a>
## `spng_get_png_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `len` | `size_t *` | Parameter of the source C declaration. |
| `error` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_get_png_buffer(ctx := input_ctx; len := input_len; error := input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:450](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L450) · [example.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e04feba715e4063b"></a>
## `spng_get_row_info`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `row_info` | `struct spng_row_info *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_get_row_info(ctx := input_ctx; row_info := input_row_info)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:473](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L473) · [spng.h:474](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L474) · [example.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L197)


<a id="method-capi_f47f9d8011342bcc"></a>
## `spng_get_sbit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `sbit` | `struct spng_sbit *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_sbit(ctx := input_ctx; sbit := input_sbit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:492](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L492)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2bc33c178583cec"></a>
## `spng_get_splt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `splt` | `struct spng_splt *` | Parameter of the source C declaration. |
| `n_splt` | `uint32_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t * n_splt )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_splt(ctx := input_ctx; splt := input_splt; n_splt := input_n_splt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:498](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L498)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d4f8083ddb456a8"></a>
## `spng_get_srgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `rendering_intent` | `uint8_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_srgb ( spng_ctx * ctx , uint8_t * rendering_intent )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_srgb(ctx := input_ctx; rendering_intent := input_rendering_intent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:493](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L493)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_85d86ee91fa46533"></a>
## `spng_get_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `text` | `struct spng_text *` | Parameter of the source C declaration. |
| `n_text` | `uint32_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_get_text(ctx := input_ctx; text := input_text; n_text := input_n_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:494](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L494) · [example.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L217)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_43883c54941048ea"></a>
## `spng_get_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `time` | `struct spng_time *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_time(ctx := input_ctx; time := input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:499](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L499)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63204cdff044708e"></a>
## `spng_get_trns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `trns` | `struct spng_trns *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_trns(ctx := input_ctx; trns := input_trns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:486](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L486)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d605b95fb618cd95"></a>
## `spng_get_unknown_chunks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chunks` | `struct spng_unknown_chunk *` | Parameter of the source C declaration. |
| `n_chunks` | `uint32_t *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_get_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t * n_chunks )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_get_unknown_chunks(ctx := input_ctx; chunks := input_chunks; n_chunks := input_n_chunks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:500](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L500)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_20847bca5987fab3"></a>
## `spng_set_bkgd`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `bkgd` | `struct spng_bkgd *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_bkgd ( spng_ctx * ctx , struct spng_bkgd * bkgd )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_bkgd(ctx := input_ctx; bkgd := input_bkgd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:518](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L518)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d165cf79c69697a7"></a>
## `spng_set_chrm`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chrm` | `struct spng_chrm *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_chrm ( spng_ctx * ctx , struct spng_chrm * chrm )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_chrm(ctx := input_ctx; chrm := input_chrm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:510](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L510)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea4af888dd2f8b7f"></a>
## `spng_set_chrm_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chrm_int` | `struct spng_chrm_int *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_chrm_int ( spng_ctx * ctx , struct spng_chrm_int * chrm_int )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_chrm_int(ctx := input_ctx; chrm_int := input_chrm_int)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:511](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L511)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c5cdda4b1ce8edfa"></a>
## `spng_set_chunk_limits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chunk_size` | `size_t` | Parameter of the source C declaration. |
| `cache_size` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_set_chunk_limits(ctx := input_ctx; chunk_size := input_chunk_size; cache_size := input_cache_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:455](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L455) · [example.c:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3dbde7db46bafc02"></a>
## `spng_set_crc_action`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `critical` | `int` | Parameter of the source C declaration. |
| `ancillary` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_set_crc_action(ctx := input_ctx; critical := input_critical; ancillary := input_ancillary)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:458](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L458) · [example.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L107)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ef6e8b6578d40e63"></a>
## `spng_set_exif`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `exif` | `struct spng_exif *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_exif ( spng_ctx * ctx , struct spng_exif * exif )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_exif(ctx := input_ctx; exif := input_exif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:527](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L527)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_872c65ae304a9c91"></a>
## `spng_set_gama`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `gamma` | `double` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_gama ( spng_ctx * ctx , double gamma )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_gama(ctx := input_ctx; gamma := input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:512](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L512)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76554bfab8ea74de"></a>
## `spng_set_gama_int`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `gamma` | `uint32_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_gama_int ( spng_ctx * ctx , uint32_t gamma )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_gama_int(ctx := input_ctx; gamma := input_gamma)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:513](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L513)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_432676ad50ad00a4"></a>
## `spng_set_hist`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `hist` | `struct spng_hist *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_hist ( spng_ctx * ctx , struct spng_hist * hist )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_hist(ctx := input_ctx; hist := input_hist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:519](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ad1202d5dfc8748"></a>
## `spng_set_iccp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `iccp` | `struct spng_iccp *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_iccp ( spng_ctx * ctx , struct spng_iccp * iccp )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_iccp(ctx := input_ctx; iccp := input_iccp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:514](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L514)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0c3d40e83d63d10"></a>
## `spng_set_ihdr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `ihdr` | `struct spng_ihdr *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_set_ihdr(ctx := input_ctx; ihdr := input_ihdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:507](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L507) · [example.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L28)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cce390d3e476e845"></a>
## `spng_set_image_limits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `width` | `uint32_t` | Parameter of the source C declaration. |
| `height` | `uint32_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_image_limits ( spng_ctx * ctx , uint32_t width , uint32_t height )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_image_limits(ctx := input_ctx; width := input_width; height := input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:452](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L452)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1faf385647f51d00"></a>
## `spng_set_offs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `offs` | `struct spng_offs *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_offs ( spng_ctx * ctx , struct spng_offs * offs )
```

Official extensions

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_offs(ctx := input_ctx; offs := input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:525](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L525) · [spng.h:526](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L526)


<a id="method-capi_9f4f202d67e4017f"></a>
## `spng_set_option`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `option` | `enum spng_option` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_set_option(ctx := input_ctx; option := input_option; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:460](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L460) · [example.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bb795d9db1b20869"></a>
## `spng_set_phys`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `phys` | `struct spng_phys *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_phys ( spng_ctx * ctx , struct spng_phys * phys )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_phys(ctx := input_ctx; phys := input_phys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:520](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L520)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_67e9e850aeea4636"></a>
## `spng_set_plte`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `plte` | `struct spng_plte *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_plte ( spng_ctx * ctx , struct spng_plte * plte )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_plte(ctx := input_ctx; plte := input_plte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:508](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L508)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_552c6bea3d2b8eb0"></a>
## `spng_set_png_buffer`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `buf` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_png_buffer ( spng_ctx * ctx , const void * buf , size_t size )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_png_buffer(ctx := input_ctx; buf := input_buf; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:446](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L446)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_134d31867d5e71c0"></a>
## `spng_set_png_file`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `file` | `FILE *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_set_png_file(ctx := input_ctx; file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:448](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L448) · [example.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e907cbd398cc104f"></a>
## `spng_set_png_stream`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `rw_func` | `spng_rw_fn *` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_png_stream ( spng_ctx * ctx , spng_rw_fn * rw_func , void * user )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_png_stream(ctx := input_ctx; rw_func := input_rw_func; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:447](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L447)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8f430d3fee5d574c"></a>
## `spng_set_sbit`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `sbit` | `struct spng_sbit *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_sbit ( spng_ctx * ctx , struct spng_sbit * sbit )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_sbit(ctx := input_ctx; sbit := input_sbit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:515](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L515)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4e4b724b67114884"></a>
## `spng_set_splt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `splt` | `struct spng_splt *` | Parameter of the source C declaration. |
| `n_splt` | `uint32_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_splt ( spng_ctx * ctx , struct spng_splt * splt , uint32_t n_splt )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_splt(ctx := input_ctx; splt := input_splt; n_splt := input_n_splt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:521](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L521)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_584d1d5b95625ef9"></a>
## `spng_set_srgb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `rendering_intent` | `uint8_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_srgb ( spng_ctx * ctx , uint8_t rendering_intent )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_srgb(ctx := input_ctx; rendering_intent := input_rendering_intent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:516](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L516)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4bce1856987fa2fe"></a>
## `spng_set_text`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `text` | `struct spng_text *` | Parameter of the source C declaration. |
| `n_text` | `uint32_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_text ( spng_ctx * ctx , struct spng_text * text , uint32_t n_text )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_text(ctx := input_ctx; text := input_text; n_text := input_n_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:517](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L517)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0561429a0da53c52"></a>
## `spng_set_time`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `time` | `struct spng_time *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_time ( spng_ctx * ctx , struct spng_time * time )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_time(ctx := input_ctx; time := input_time)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:522](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L522)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_68a86cf2ff716256"></a>
## `spng_set_trns`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `trns` | `struct spng_trns *` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_trns ( spng_ctx * ctx , struct spng_trns * trns )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_trns(ctx := input_ctx; trns := input_trns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:509](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L509)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1772870dbe4b966"></a>
## `spng_set_unknown_chunks`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ctx` | `spng_ctx *` | Parameter of the source C declaration. |
| `chunks` | `struct spng_unknown_chunk *` | Parameter of the source C declaration. |
| `n_chunks` | `uint32_t` | Parameter of the source C declaration. |

```c
SPNG_API int spng_set_unknown_chunks ( spng_ctx * ctx , struct spng_unknown_chunk * chunks , uint32_t n_chunks )
```

**Native result:** `int`.

**Call shape:**

```lm2
image\libspng\spng_set_unknown_chunks(ctx := input_ctx; chunks := input_chunks; n_chunks := input_n_chunks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:523](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L523)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_62a2bb3ea6e3219e"></a>
## `spng_strerror`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `err` | `int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
image\libspng\spng_strerror(err := input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [spng.h:530](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L530) · [example.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libspng/examples/example.c#L39)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9df1417cdd8fcdb"></a>
## `spng_version_string`

### Arguments

No arguments.

```c
SPNG_API const char * spng_version_string ( void )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
image\libspng\spng_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [spng.h:531](https://github.com/randy408/libspng/blob/fb768002d4288590083a476af628e51c3f1d47cd/spng/spng.h#L531)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
