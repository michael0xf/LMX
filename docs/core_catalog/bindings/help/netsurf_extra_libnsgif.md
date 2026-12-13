# netsurf_extra:libnsgif — method reference

Pinned source version: `1.0.0`. License: MIT.

<a id="example"></a>
## LMX example · `nsgif_local_palette`

The first frame of a parsed GIF uses the global palette. Ask for frame 0’s own palette with room for `NSGIF_MAX_COLOURS` colours and a count field.

```lm2
HasLocalPalette:
    const: @image\libnsgif\nsgif_t: gif
    @[]uint32_t: palette
    @size_t: entries
    return: native_bool
    run:
        uint32_t: frame := 0
        return: image\libnsgif\nsgif_local_palette(gif frame palette entries)
```

The method returns false. The frame has no local palette, so use the global palette.

[`nsgif_local_palette`](#method-capi_7824027916fd19fc)

## Practical examples

- [Decode a GIF frame](#scenario-more_data_nsgif_frame)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_98e336c155c20086"></a>
## `nsgif_create`

Create the NSGIF object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bitmap_vt` | `const: @nsgif_bitmap_cb_vt` | [in] Bitmap operation functions v-table. |
| `bitmap_fmt` | `nsgif_bitmap_fmt_t` | [in] Bitmap pixel format specification. |
| `gif_out` | `@@nsgif_t` | [out] Return `nsgif_t` object on success. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_create ( const nsgif_bitmap_cb_vt * bitmap_vt , nsgif_bitmap_fmt_t bitmap_fmt , nsgif_t * * gif_out )
```

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_create`](../image.lm2#L66091):**

```lm2
image\libnsgif\nsgif_create(input_bitmap_vt input_bitmap_fmt input_gif_out)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1492)

Source: [gif.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1491) · [nsgif.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-251) · [LMX adapter: image.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66080) · [nsgif.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-260) · [LMX adapter: image.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66080)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:260 (libnsgif: nsgif_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-260) · [LMX adapter: image.lm2:66080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66080)


<a id="method-capi_246cd58d9ad18755"></a>
## `nsgif_data_complete`

Tell libnsgif that all the gif data has been provided.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |

```c
void nsgif_data_complete ( nsgif_t * gif )
```

**Native result:** `void`.

**Call shape [`nsgif_data_complete`](../image.lm2#L66341):**

```lm2
image\libnsgif\nsgif_data_complete(input_gif)
```

<details>
<summary>Details from the library documentation</summary>

Call this after calling `nsgif_data_scan` with the the entire GIF
source data. You can call `nsgif_data_scan` multiple times up until
this is called, and after this is called, `nsgif_data_scan` will
return an error.

You can decode a GIF before this is called, however, it will fail to
decode any truncated final frame data and will not perform loops when
driven via `nsgif_frame_prepare` (because it doesn't know if there
will be more frames supplied in future data).

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1767)

Source: [gif.c:1766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1766) · [nsgif.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-306) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336) · [nsgif.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-321) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:321 (libnsgif: nsgif_data_complete)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-321) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336)


<a id="method-capi_2c56dfa10ef8b568"></a>
## `nsgif_data_scan`

Scan the source image data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object. |
| `size` | `size_t` | [in] Number of bytes in data. |
| `data` | `const: @uint8_t` | [in] Raw source GIF data. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_data_scan ( nsgif_t * gif , size_t size , const uint8_t * data )
```

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_data_scan`](../image.lm2#L66170):**

```lm2
image\libnsgif\nsgif_data_scan(input_gif input_size input_data)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [gif.c:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1612)

Source: [gif.c:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1611) · [nsgif.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-272) · [LMX adapter: image.lm2:66159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66159) · [nsgif.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-301) · [LMX adapter: image.lm2:66159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66159)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:301 (libnsgif: nsgif_data_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-301) · [LMX adapter: image.lm2:66159](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66159)


<a id="method-capi_f91738f806f53732"></a>
## `nsgif_destroy`

Free a NSGIF object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The NSGIF to free. |

```c
void nsgif_destroy ( nsgif_t * gif )
```

**Native result:** `void`.

**Call shape [`nsgif_destroy`](../image.lm2#L66347):**

```lm2
image\libnsgif\nsgif_destroy(input_gif)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1387)

Source: [gif.c:1386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1386) · [nsgif.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-265) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336) · [nsgif.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-270) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:270 (libnsgif: nsgif_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-270) · [LMX adapter: image.lm2:66336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66336)


<a id="method-capi_bf297ee77f7bb39e"></a>
## `nsgif_frame_decode`

Decodes a GIF frame.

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

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_frame_decode`](../image.lm2#L66200):**

```lm2
image\libnsgif\nsgif_frame_decode(input_gif input_frame input_bitmap)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1951)

Source: [gif.c:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1950) · [nsgif.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-348) · [LMX adapter: image.lm2:66188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66188) · [nsgif.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-358) · [LMX adapter: image.lm2:66188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66188)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:358 (libnsgif: nsgif_frame_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-358) · [LMX adapter: image.lm2:66188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66188)

<a id="scenario-more_data_nsgif_frame"></a>
**Decode a GIF frame**

Give the decoder an embedded GIF and explicitly mark the end of input. Scanning exposes dimensions and frame count before a frame bitmap is decoded.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/netsurf_extra_libnsgif.lm2"
include: "fixtures/more_data_nsgif_frame.lm3"

NsgifFrame:
    return: int
    run:
        NsGifNative\BitmapCallbacks: callbacks := NsGifNative\bitmapCallbacks()
        @image\libnsgif\nsgif_t: decoder
        @image\libnsgif\nsgif_bitmap_t: bitmap
        Standard\assert(image\nsgif_create(@callbacks, NsGifNative\NSGIF_BITMAP_FMT_R8G8B8A8(), @decoder) = NsGifNative\NSGIF_OK())
        Standard\assert(image\nsgif_data_scan(decoder, 35, @GifFrameFixture\bytes[0]) = NsGifNative\NSGIF_OK())
        image\nsgif_data_complete(decoder)
        const: @image\libnsgif\nsgif_info_t: info := image\nsgif_get_info(decoder)
        Standard\assert(info != 0 && info\width = 1 && info\height = 1 && info\frame_count = 1)
        Standard\assert(image\nsgif_frame_decode(decoder, 0, @bitmap) = NsGifNative\NSGIF_OK())
        @uint8_t: pixel := NsGifNative\pixelBuffer(bitmap)
        Standard\assert(pixel[0] = 255 && pixel[1] = 0 && pixel[2] = 0 && pixel[3] = 255)
        image\nsgif_destroy(decoder)
        Standard\puts("GIF frame 0: RGBA 255, 0, 0, 255")
        return: 0
```

The GIF has one 1×1 frame containing an opaque red pixel. The decoder owns its frame buffer and releases it through the supplied callbacks.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_nsgif_frame.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f79d51bb6df6f93e"></a>
## `nsgif_frame_prepare`

Prepare to show a frame.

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

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_frame_prepare`](../image.lm2#L66154):**

```lm2
image\libnsgif\nsgif_frame_prepare(input_gif input_area input_delay_cs input_frame_new)
```

<details>
<summary>Details from the library documentation</summary>

If this is the last frame of an animation with a finite loop count, the
returned `delay_cs` will be `NSGIF_INFINITE`, indicating that the frame
should be shown forever.

Note that if `nsgif_data_complete` has not been called on this gif,
animated GIFs will not loop back to the start. Instead it will return
NSGIF_ERR_END_OF_DATA.

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1877)

Source: [gif.c:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1876) · [nsgif.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-324) · [LMX adapter: image.lm2:66142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66142) · [nsgif.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-342) · [LMX adapter: image.lm2:66142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:342 (libnsgif: nsgif_frame_prepare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-342) · [LMX adapter: image.lm2:66142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66142)


<a id="method-capi_033b2f8e2b6ab4f6"></a>
## `nsgif_get_frame_info`

Get information about a GIF from an `nsgif_t` object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] The `nsgif_t` object to get frame info for. |
| `frame` | `uint32_t` | [in] The frame number to get info for. |

**LMX result type:** `const: @nsgif_frame_info_t`.

```c
const nsgif_frame_info_t * nsgif_get_frame_info ( const nsgif_t * gif , uint32_t frame )
```

**Result:** The gif frame info, or NULL on error.

**Call shape [`nsgif_get_frame_info`](../image.lm2#L66105):**

```lm2
image\libnsgif\nsgif_get_frame_info(input_gif input_frame)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1994)

Source: [gif.c:1993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1993) · [nsgif.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-452) · [LMX adapter: image.lm2:66096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66096) · [nsgif.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-460) · [LMX adapter: image.lm2:66096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66096)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:460 (libnsgif: nsgif_get_frame_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-460) · [LMX adapter: image.lm2:66096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66096)


<a id="method-capi_ee651b4a8b37800a"></a>
## `nsgif_get_info`

Get information about a GIF from an `nsgif_t` object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] The `nsgif_t` object to get info for. |

**LMX result type:** `const: @nsgif_info_t`.

```c
const nsgif_info_t * nsgif_get_info ( const nsgif_t * gif )
```

**Result:** The gif info, or NULL on error.

**Call shape [`nsgif_get_info`](../image.lm2#L66320):**

```lm2
image\libnsgif\nsgif_get_info(input_gif)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1988)

Source: [gif.c:1987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1987) · [nsgif.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-443) · [LMX adapter: image.lm2:66313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66313) · [nsgif.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-450) · [LMX adapter: image.lm2:66313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66313)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:450 (libnsgif: nsgif_get_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-450) · [LMX adapter: image.lm2:66313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66313)


<a id="method-capi_7ced7007f6340456"></a>
## `nsgif_global_palette`

Get the global colour palette.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] The `nsgif_t` object. |
| `table` | `@[]uint32_t` | [out] Client buffer to hold the colour table. |
| `entries` | `@size_t` | [out] The number of used entries in the colour table. |

```c
void nsgif_global_palette ( const nsgif_t * gif , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

**Native result:** `void`.

**Call shape [`nsgif_global_palette`](../image.lm2#L66119):**

```lm2
image\libnsgif\nsgif_global_palette(input_gif input_table input_entries)
```

<details>
<summary>Details from the library documentation</summary>

If the GIF has no global colour table, this will return the default
colour palette.

Colours in same pixel format as `nsgif_bitmap_t`.

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:2006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2006)

Source: [gif.c:2005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2005) · [nsgif.h:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-464) · [LMX adapter: image.lm2:66110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66110) · [nsgif.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-476) · [LMX adapter: image.lm2:66110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:476 (libnsgif: nsgif_global_palette)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-476) · [LMX adapter: image.lm2:66110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66110)


<a id="method-capi_7824027916fd19fc"></a>
## `nsgif_local_palette`

Get the local colour palette for a frame.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `const: @nsgif_t` | [in] The `nsgif_t` object. |
| `frame` | `uint32_t` | [in] The frame to get the palette for. |
| `table` | `@[]uint32_t` | [out] Client buffer to hold the colour table. |
| `entries` | `@size_t` | [out] The number of used entries in the colour table. |

**LMX result type:** `native_bool`.

```c
bool nsgif_local_palette ( const nsgif_t * gif , uint32_t frame , uint32_t table [ NSGIF_MAX_COLOURS ] , size_t * entries )
```

**Result:** true if a palette is returned, false otherwise.

**Call shape [`nsgif_local_palette`](../image.lm2#L66137):**

```lm2
image\libnsgif\nsgif_local_palette(input_gif input_frame input_table input_entries)
```

<details>
<summary>Details from the library documentation</summary>

Frames may have no local palette. In this case they use the global palette.
This function returns false if the frame has no local palette.

Colours in same pixel format as `nsgif_bitmap_t`.

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2018)

Source: [gif.c:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2017) · [nsgif.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-481) · [LMX adapter: image.lm2:66124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66124) · [nsgif.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-495) · [LMX adapter: image.lm2:66124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:495 (libnsgif: nsgif_local_palette)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-495) · [LMX adapter: image.lm2:66124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66124)


<a id="method-capi_5acdbee38771f57c"></a>
## `nsgif_reset`

Reset a GIF animation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] A `nsgif_t` object. |

**LMX result type:** `nsgif_error`.

```c
nsgif_error nsgif_reset ( nsgif_t * gif )
```

**Result:** NSGIF_OK on success, or appropriate error otherwise.

**Call shape [`nsgif_reset`](../image.lm2#L66332):**

```lm2
image\libnsgif\nsgif_reset(input_gif)
```

<details>
<summary>Details from the library documentation</summary>

Some animations are only meant to loop N times, and then show the
final frame forever. This function resets the loop and frame counters,
so that the animation can be replayed without the overhead of recreating
the `nsgif_t` object and rescanning the raw data.

</details>

**C implementation:** [gif.c:1867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1867)

Source: [nsgif.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-363) · [LMX adapter: image.lm2:66325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66325) · [nsgif.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-375) · [LMX adapter: image.lm2:66325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66325)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:375 (libnsgif: nsgif_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-375) · [LMX adapter: image.lm2:66325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66325)


<a id="method-capi_d009b30a7b436657"></a>
## `nsgif_set_frame_delay_behaviour`

Configure handling of small frame delays.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@nsgif_t` | [in] The `nsgif_t` object to configure. |
| `delay_min` | `uint16_t` | [in] The minimum frame delay in centiseconds. |
| `delay_default` | `uint16_t` | [in] The delay to use if a frame delay is less than `delay_min`. |

```c
void nsgif_set_frame_delay_behaviour ( nsgif_t * gif , uint16_t delay_min , uint16_t delay_default )
```

**Native result:** `void`.

**Call shape [`nsgif_set_frame_delay_behaviour`](../image.lm2#L66183):**

```lm2
image\libnsgif\nsgif_set_frame_delay_behaviour(input_gif input_delay_min input_delay_default)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [gif.c:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1518)

Source: [gif.c:1517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-1517) · [nsgif.h:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-501) · [LMX adapter: image.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66175) · [nsgif.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-527) · [LMX adapter: image.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:527 (libnsgif: nsgif_set_frame_delay_behaviour)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-527) · [LMX adapter: image.lm2:66175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66175)


<a id="method-capi_2c8edb29c9478e34"></a>
## `nsgif_str_disposal`

Convert a disposal method to a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `disposal` | `enum_nsgif_disposal` | [in] The disposal method to convert. |

**LMX result type:** `const: @char`.

```c
const char * nsgif_str_disposal ( enum nsgif_disposal disposal )
```

**Result:** String representation of given disposal method.

**Call shape [`nsgif_str_disposal`](../image.lm2#L66075):**

```lm2
image\libnsgif\nsgif_str_disposal(input_disposal)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:2065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2065)

Source: [gif.c:2064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2064) · [nsgif.h:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-414) · [LMX adapter: image.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66068) · [nsgif.h:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-420) · [LMX adapter: image.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66068)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:420 (libnsgif: nsgif_str_disposal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-420) · [LMX adapter: image.lm2:66068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66068)


<a id="method-capi_8e35f8b1b5e35732"></a>
## `nsgif_strerror`

Convert an error code to a string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `nsgif_error` | [in] The error code to convert. |

**LMX result type:** `const: @char`.

```c
const char * nsgif_strerror ( nsgif_error err )
```

**Result:** String representation of given error code.

**Call shape [`nsgif_strerror`](../image.lm2#L66260):**

```lm2
image\libnsgif\nsgif_strerror(input_err)
```

<details>
<summary>Details from the library documentation</summary>

exported function documented in nsgif.h

</details>

**C implementation:** [gif.c:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2043)

Source: [gif.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Fsrc%2Fgif.c&lang=en#line-2042) · [nsgif.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-243) · [LMX adapter: image.lm2:66253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66253) · [nsgif.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-249) · [LMX adapter: image.lm2:66253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66253)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: nsgif.h:249 (libnsgif: nsgif_strerror)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibnsgif%2Finclude%2Fnsgif.h&lang=en#line-249) · [LMX adapter: image.lm2:66253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-66253)
