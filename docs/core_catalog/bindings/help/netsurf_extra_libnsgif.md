# netsurf_extra:libnsgif — method reference

Pinned source version: `1.0.0`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_98e336c155c20086"></a>
## `nsgif_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitmap_vt` | `@const_nsgif_bitmap_cb_vt` | [in] Bitmap operation functions v-table. |
| `bitmap_fmt` | `nsgif_bitmap_fmt_t` | [in] Bitmap pixel format specification. |
| `gif_out` | `@@nsgif_t` | [out] Return `nsgif_t` object on success. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_create ( const nsgif_bitmap_cb_vt * bitmap_vt , nsgif_bitmap_fmt_t bitmap_fmt , nsgif_t * * gif_out )
```

Create the NSGIF object.

exported function documented in nsgif.h

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_create`](../image.lm2#L67336):**

```lm2
image\libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1492)

Source: [gif.c:1491](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1491) · [nsgif.h:251](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L251) · [nsgif.h:260](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_create](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L260)


<a id="method-capi_246cd58d9ad18755"></a>
## `nsgif_data_complete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |

```c
void nsgif_data_complete ( nsgif_t * gif )
```

Tell libnsgif that all the gif data has been provided.

Call this after calling `nsgif_data_scan` with the the entire GIF
source data. You can call `nsgif_data_scan` multiple times up until
this is called, and after this is called, `nsgif_data_scan` will
return an error.

You can decode a GIF before this is called, however, it will fail to
decode any truncated final frame data and will not perform loops when
driven via `nsgif_frame_prepare` (because it doesn't know if there
will be more frames supplied in future data).

exported function documented in nsgif.h

**Native result:** `void`.

**Call shape [`nsgif_data_complete`](../image.lm2#L67542):**

```lm2
image\libnsgif\nsgif_data_complete(input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1767)

Source: [gif.c:1766](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1766) · [nsgif.h:306](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L306) · [nsgif.h:321](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_data_complete](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L321)


<a id="method-capi_2c56dfa10ef8b568"></a>
## `nsgif_data_scan`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |
| `size` | `size_t` | [in] Number of bytes in data. |
| `data` | `const_uint8_t_ptr` | [in] Raw source GIF data. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_data_scan ( nsgif_t * gif , size_t size , const uint8_t * data )
```

Scan the source image data.

This is used to feed the source data into LibNSGIF. This must be called
before calling `nsgif_frame_decode`.

It can be called multiple times with, with increasing sizes. If it is called
several times, as more data is available (e.g. slow network fetch) the data
already given to `nsgif_data_scan` must be provided each time.

Once all the data has been provided, call `nsgif_data_complete`.

For example, if you call `nsgif_data_scan` with 25 bytes of data, and then
fetch another 10 bytes, you would need to call `nsgif_data_scan` with a
size of 35 bytes, and the whole 35 bytes must be contiguous memory. It is
safe to `realloc` the source buffer between calls to `nsgif_data_scan`.
(The actual data pointer is allowed to be different.)

If an error occurs, all previously scanned frames are retained.

Note that an error returned from this function is purely informational.
So long as at least one frame is available, you can display frames.

exported function documented in nsgif.h

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_data_scan`](../image.lm2#L67416):**

```lm2
image\libnsgif\nsgif_data_scan(input_gif input_size input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1612)

Source: [gif.c:1611](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1611) · [nsgif.h:272](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L272) · [nsgif.h:301](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L301)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_data_scan](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L301)


<a id="method-capi_f91738f806f53732"></a>
## `nsgif_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The NSGIF to free. |

```c
void nsgif_destroy ( nsgif_t * gif )
```

Free a NSGIF object.

exported function documented in nsgif.h

**Native result:** `void`.

**Call shape [`nsgif_destroy`](../image.lm2#L67548):**

```lm2
image\libnsgif\nsgif_destroy(input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1387)

Source: [gif.c:1386](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1386) · [nsgif.h:265](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L265) · [nsgif.h:270](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L270)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_destroy](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L270)


<a id="method-capi_bf297ee77f7bb39e"></a>
## `nsgif_frame_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |
| `frame` | `uint32_t` | [in] The frame number to decode. |
| `bitmap` | `@@nsgif_bitmap_t` | [out] On success, returns pointer to the client-allocated, nsgif-owned client bitmap structure. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_frame_decode ( nsgif_t * gif , uint32_t frame , nsgif_bitmap_t * * bitmap )
```

Decodes a GIF frame.

exported function documented in nsgif.h

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_frame_decode`](../image.lm2#L67447):**

```lm2
image\libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1951)

Source: [gif.c:1950](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1950) · [nsgif.h:348](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L348) · [nsgif.h:358](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_frame_decode](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L358)


<a id="method-capi_f79d51bb6df6f93e"></a>
## `nsgif_frame_prepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |
| `area` | `@nsgif_rect_t` | [out] The area in pixels that must be redrawn. |
| `delay_cs` | `@uint32_t` | [out] Time to wait after frame_new before next frame in cs. |
| `frame_new` | `@uint32_t` | [out] The frame to decode. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_frame_prepare ( nsgif_t * gif , nsgif_rect_t * area , uint32_t * delay_cs , uint32_t * frame_new )
```

Prepare to show a frame.

If this is the last frame of an animation with a finite loop count, the
returned `delay_cs` will be `NSGIF_INFINITE`, indicating that the frame
should be shown forever.

Note that if `nsgif_data_complete` has not been called on this gif,
animated GIFs will not loop back to the start. Instead it will return
NSGIF_ERR_END_OF_DATA.

exported function documented in nsgif.h

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_frame_prepare`](../image.lm2#L67400):**

```lm2
image\libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1877)

Source: [gif.c:1876](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1876) · [nsgif.h:324](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L324) · [nsgif.h:342](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L342)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_frame_prepare](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L342)


<a id="method-capi_033b2f8e2b6ab4f6"></a>
## `nsgif_get_frame_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@const_nsgif_t` | [in] The `nsgif_t` object to get frame info for. |
| `frame` | `uint32_t` | [in] The frame number to get info for. |

**LMX result type:** `@const_nsgif_frame_info_t`.

```c
const nsgif_frame_info_t * nsgif_get_frame_info ( const nsgif_t * gif , uint32_t frame )
```

Get information about a GIF from an `nsgif_t` object.

exported function documented in nsgif.h

**Result:** The gif frame info, or NULL on error.

**Call shape [`nsgif_get_frame_info`](../image.lm2#L67350):**

```lm2
image\libnsgif\nsgif_get_frame_info(input_gif input_frame)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1994)

Source: [gif.c:1993](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1993) · [nsgif.h:452](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L452) · [nsgif.h:460](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L460)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_get_frame_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L460)


<a id="method-capi_ee651b4a8b37800a"></a>
## `nsgif_get_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@const_nsgif_t` | [in] The `nsgif_t` object to get info for. |

**LMX result type:** `@const_nsgif_info_t`.

```c
const nsgif_info_t * nsgif_get_info ( const nsgif_t * gif )
```

Get information about a GIF from an `nsgif_t` object.

exported function documented in nsgif.h

**Result:** The gif info, or NULL on error.

**Call shape [`nsgif_get_info`](../image.lm2#L67521):**

```lm2
image\libnsgif\nsgif_get_info(input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1988)

Source: [gif.c:1987](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1987) · [nsgif.h:443](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L443) · [nsgif.h:450](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L450)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_get_info](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L450)


<a id="method-capi_7ced7007f6340456"></a>
## `nsgif_global_palette`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@const_nsgif_t` | [in] The `nsgif_t` object. |
| `table` | `uint32_t_array_NSGIF_MAX_COLOURS` | [out] Client buffer to hold the colour table. |
| `entries` | `@size_t` | [out] The number of used entries in the colour table. |

```c
void nsgif_global_palette ( const nsgif_t * gif , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

Get the global colour palette.

If the GIF has no global colour table, this will return the default
colour palette.

Colours in same pixel format as `nsgif_bitmap_t`.

exported function documented in nsgif.h

**Native result:** `void`.

**Call shape [`nsgif_global_palette`](../image.lm2#L67364):**

```lm2
image\libnsgif\nsgif_global_palette(input_gif input_table input_entries)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2006)

Source: [gif.c:2005](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2005) · [nsgif.h:464](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L464) · [nsgif.h:476](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L476)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_global_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L476)


<a id="method-capi_7824027916fd19fc"></a>
## `nsgif_local_palette`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@const_nsgif_t` | [in] The `nsgif_t` object. |
| `frame` | `uint32_t` | [in] The frame to get the palette for. |
| `table` | `uint32_t_array_NSGIF_MAX_COLOURS` | [out] Client buffer to hold the colour table. |
| `entries` | `@size_t` | [out] The number of used entries in the colour table. |

**LMX result type:** `native_bool`.

```c
bool nsgif_local_palette ( const nsgif_t * gif , uint32_t frame , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

Get the local colour palette for a frame.

Frames may have no local palette. In this case they use the global palette.
This function returns false if the frame has no local palette.

Colours in same pixel format as `nsgif_bitmap_t`.

exported function documented in nsgif.h

**Result:** true if a palette is returned, false otherwise.

**Call shape [`nsgif_local_palette`](../image.lm2#L67382):**

```lm2
image\libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2018)

Source: [gif.c:2017](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2017) · [nsgif.h:481](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L481) · [nsgif.h:495](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_local_palette](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L495)


<a id="method-capi_5acdbee38771f57c"></a>
## `nsgif_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] A `nsgif_t` object. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_reset ( nsgif_t * gif )
```

Reset a GIF animation.

Some animations are only meant to loop N times, and then show the
final frame forever. This function resets the loop and frame counters,
so that the animation can be replayed without the overhead of recreating
the `nsgif_t` object and rescanning the raw data.

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_reset`](../image.lm2#L67533):**

```lm2
image\libnsgif\nsgif_reset(input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1867)

Source: [nsgif.h:363](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L363) · [nsgif.h:375](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_reset](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L375)


<a id="method-capi_d009b30a7b436657"></a>
## `nsgif_set_frame_delay_behaviour`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object to configure. |
| `delay_min` | `uint16_t` | [in] The minimum frame delay in centiseconds. |
| `delay_default` | `uint16_t` | [in] The delay to use if a frame delay is less than `delay_min`. |

```c
void nsgif_set_frame_delay_behaviour ( nsgif_t * gif , uint16_t delay_min , uint16_t delay_default )
```

Configure handling of small frame delays.

Historically people created GIFs with a tiny frame delay, however the slow
hardware of the time meant they actually played much slower. As computers
sped up, to prevent animations playing faster than intended, decoders came
to ignore overly small frame delays.

By default a `nsgif_frame_prepare`() managed animation will override
frame delays of less than 2 centiseconds with a default frame delay of
10 centiseconds. This matches the behaviour of web browsers and other
renderers.

Both the minimum and the default values can be overridden for a given GIF
by the client. To get frame delays exactly as specified by the GIF file, set
`delay_min` to zero.

Note that this does not affect the frame delay in the frame info
(`nsgif_frame_info_t`) structure, which will always contain values
specified by the GIF.

exported function documented in nsgif.h

**Native result:** `void`.

**Call shape [`nsgif_set_frame_delay_behaviour`](../image.lm2#L67430):**

```lm2
image\libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1518)

Source: [gif.c:1517](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L1517) · [nsgif.h:501](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L501) · [nsgif.h:527](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L527)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_set_frame_delay_behaviour](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L527)


<a id="method-capi_2c8edb29c9478e34"></a>
## `nsgif_str_disposal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `disposal` | `enum_nsgif_disposal` | [in] The disposal method to convert. |

**LMX result type:** `const_char_ptr`.

```c
const char * nsgif_str_disposal ( enum nsgif_disposal disposal )
```

Convert a disposal method to a string.

exported function documented in nsgif.h

**Result:** String representation of given disposal method.

**Call shape [`nsgif_str_disposal`](../image.lm2#L67320):**

```lm2
image\libnsgif\nsgif_str_disposal(input_disposal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2065)

Source: [gif.c:2064](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2064) · [nsgif.h:414](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L414) · [nsgif.h:420](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L420)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_str_disposal](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L420)


<a id="method-capi_8e35f8b1b5e35732"></a>
## `nsgif_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `nsgif_error` | [in] The error code to convert. |

**LMX result type:** `const_char_ptr`.

```c
const char * nsgif_strerror ( nsgif_error err )
```

Convert an error code to a string.

exported function documented in nsgif.h

**Result:** String representation of given error code.

**Call shape [`nsgif_strerror`](../image.lm2#L67489):**

```lm2
image\libnsgif\nsgif_strerror(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [gif.c:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2043)

Source: [gif.c:2042](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/src/gif.c#L2042) · [nsgif.h:243](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L243) · [nsgif.h:249](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L249)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: libnsgif: nsgif_strerror](https://github.com/netsurf-browser/libnsgif/blob/b9e3b0aadce374cce45c34feb55ad73a3381ff98/include/nsgif.h#L249)
