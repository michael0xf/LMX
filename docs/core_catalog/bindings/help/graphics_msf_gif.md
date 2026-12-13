# graphics:msf_gif — method reference

Pinned source version: `v2.4`. License: MIT OR Unlicense.

<a id="example"></a>
## LMX example · `msf_gif_begin`

Begin a 16 × 16 GIF animation with a fresh zero-initialized encoder state.

```lm2
StartAnimation:
    @image\msf_gif\MsfGifState: encoder
    return: int
    run:
        int: width := 16
        int: height := 16
        return: image\msf_gif\msf_gif_begin(encoder width height)
```

A result of 1 means frames can be added. Finish with `msf_gif_end` and release the resulting buffer with `msf_gif_free` after use.

[`msf_gif_begin`](#method-capi_a98b7ab22c3a203c)

## Practical examples

- [Build a GIF in memory and read its frame](#scenario-more_systems_msf_gif_memory)

## Function examples

[`msf_gif_end`](#worked-capi_e362bf5394bf3291)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a98b7ab22c3a203c"></a>
## `msf_gif_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |
| `width` | `int` | Image width in pixels. |
| `height` | `int` | Image height in pixels. |

**LMX result type:** `int`.

```c
int msf_gif_begin ( MsfGifState * handle , int width , int height )
```

**Result:** Non-zero on success, 0 on error.

**Call shape [`msf_gif_begin`](../image.lm2#L72407):**

```lm2
image\msf_gif\msf_gif_begin(input_handle input_width input_height)
```

**Implementation in header:** [msf_gif.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-560) · [LMX adapter: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72397)

Source: [msf_gif.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-114) · [LMX adapter: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72397) · [msf_gif.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-119) · [LMX adapter: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72397) · [msf_gif.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-119) · [LMX adapter: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72397)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:119 (msf_gif: msf_gif_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-119) · [LMX adapter: image.lm2:72397](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72397)

<a id="scenario-more_systems_msf_gif_memory"></a>
**Build a GIF in memory and read its frame**

Encode a red 2 × 2 image as GIF with a delay of ten hundredths of a second. Read the result with stb_image, which supports GIF local palettes.

```lm3
include: "../bindings/image.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMsfGifMemory:
    return: int
    run:
        []uchar: pixels := [255 0 0 255 255 0 0 255 255 0 0 255 255 0 0 255]
        image\msf_gif\MsfGifState: state
        Standard\memset(@state 0 sizeof(state))
        Standard\assert(image\msf_gif\msf_gif_begin(@state 2 2))
        Standard\assert(image\msf_gif\msf_gif_frame(@state @pixels[0] 10 16 8))
        image\msf_gif\MsfGifResult: result := image\msf_gif\msf_gif_end(@state)
        Standard\assert(result\data != 0 && result\dataSize > 0)
        int: width := 0
        int: height := 0
        int: channels := 0
        @uchar: rgb := image\stb\stbi_load_from_memory(result\data result\dataSize @width @height @channels 3)
        Standard\assert(rgb != 0 && width = 2 && height = 2)
        int: i := 0
        while: i < 4
            Standard\assert(rgb[3 * i] >= 248 && rgb[3 * i + 1] <= 7 && rgb[3 * i + 2] <= 7)
            i += 1
        image\stb\stbi_image_free(rgb)
        image\msf_gif\msf_gif_free(result)
        Standard\puts("GIF memory encode: 2x2 red, delay = 10 cs")
        return: 0
```

The reader restores a red frame with the expected dimensions. Release the encoded buffer with msf_gif_free.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_msf_gif_memory.lm3&lang=en&ref=main#line-1)


<a id="method-capi_e2465970a924a42c"></a>
## `msf_gif_begin_to_file`

TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |
| `width` | `int` | Animation image width in pixels. † |
| `height` | `int` | Animation image height in pixels. † |
| `func` | `MsfGifFileWriteFunc` | Callback that writes encoded GIF bytes to the output stream. † |
| `filePointer` | `@` | Output-stream context passed to the write callback. † |

**LMX result type:** `int`.

```c
int msf_gif_begin_to_file ( MsfGifState * handle , int width , int height , MsfGifFileWriteFunc func , void * filePointer )
```

**Native result:** `int`.

**Call shape [`msf_gif_begin_to_file`](../image.lm2#L72429):**

```lm2
image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
```

<details>
<summary>Details from the library documentation</summary>

TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform.

If in doubt about which API to use, for now you should use the normal (non-file) functions above. The signature of MsfGifFileWriteFunc matches fwrite for convenience, so that you can use the C file API like so: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&handle); fclose(fp); If you use a custom file write function, you must take care to return the same values that fwrite() would return. Note that all three functions will potentially write to the file.

</details>

**Implementation in header:** [msf_gif.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-667) · [LMX adapter: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72412)

Source: [msf_gif.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-162) · [LMX adapter: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72412) · [msf_gif.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-176) · [LMX adapter: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72412) · [msf_gif.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-176) · [LMX adapter: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72412)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:176 (msf_gif: msf_gif_begin_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-176) · [LMX adapter: image.lm2:72412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72412)


<a id="method-capi_e362bf5394bf3291"></a>
## `msf_gif_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |

**LMX result type:** `MsfGifResult`.

```c
MsfGifResult msf_gif_end ( MsfGifState * handle )
```

**Result:** A block of memory containing the gif file data, or NULL on error.
You are responsible for freeing this via `msf_gif_free()`.

**Call shape [`msf_gif_end`](../image.lm2#L72478):**

```lm2
image\msf_gif\msf_gif_end(input_handle)
```

<a id="worked-capi_e362bf5394bf3291"></a>
**LMX example · `msf_gif_end`**

Collect the inputs of `msf_gif_end` in one method description.

```lm2
ReadMsfGifEnd:
    @image\msf_gif\MsfGifState: handle
    return: image\msf_gif\MsfGifResult
    run:
        return: image\msf_gif\msf_gif_end(handle)
```

Calling `run` yields a `MsfGifResult` value that another method of the same input type can receive.

**Implementation in header:** [msf_gif.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-634) · [LMX adapter: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72471)

Source: [msf_gif.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-140) · [LMX adapter: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72471) · [msf_gif.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-144) · [LMX adapter: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72471) · [msf_gif.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-144) · [LMX adapter: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72471)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:144 (msf_gif: msf_gif_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-144) · [LMX adapter: image.lm2:72471](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72471)


<a id="method-capi_bfd93ef75c1c7915"></a>
## `msf_gif_end_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |

**LMX result type:** `int`.

```c
int msf_gif_end_to_file ( MsfGifState * handle )
```

**Native result:** `int`.

**Call shape [`msf_gif_end_to_file`](../image.lm2#L72487):**

```lm2
image\msf_gif\msf_gif_end_to_file(input_handle)
```

**Implementation in header:** [msf_gif.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-684) · [LMX adapter: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72482)

Source: [msf_gif.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-178) · [LMX adapter: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72482) · [msf_gif.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-178) · [LMX adapter: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72482)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:178 (msf_gif: msf_gif_end_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-178) · [LMX adapter: image.lm2:72482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72482)


<a id="method-capi_3ceab790ef2a7849"></a>
## `msf_gif_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |
| `pixelData` | `@uint8_t` | Pointer to raw framebuffer data. Rows must be contiguous in memory, in RGBA8 format (or BGRA8 if you have set `msf_gif_bgra_flag = true`). Note: This function does NOT free `pixelData`. You must free it yourself afterwards. |
| `centiSecondsPerFrame` | `int` | How many hundredths of a second this frame should be displayed for. Note: This being specified in centiseconds is a limitation of the GIF format. |
| `quality` | `int` | This parameter limits the maximum color accuracy for quantization. Actual color accuracy varies dynamically based on how many colors are used in the frame. `quality` is clamped between 1 and 16. The recommended default is 16. Lowering this value can result in smaller gifs and slightly faster exports, but the resulting gifs may look noticeably worse with a more extreme dither pattern. |
| `pitchInBytes` | `int` | The number of bytes from the beginning of one row of pixels to the beginning of the next. If zero, the rows will be assumed to be contiguous (equivalent to `width * 4`). If negative, the rows will be reversed, thus flipping the image vertically. Regardless, `pixelData` should always point to the *first* row in memory, not the last. |

**LMX result type:** `int`.

```c
int msf_gif_frame ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Result:** Non-zero on success, 0 on error.

**Call shape [`msf_gif_frame`](../image.lm2#L72457):**

```lm2
image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

**Implementation in header:** [msf_gif.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-607) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)

Source: [msf_gif.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-121) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434) · [msf_gif.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-138) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434) · [msf_gif.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-138) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:138 (msf_gif: msf_gif_frame)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-138) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)


<a id="method-capi_9736a133ad7c4c13"></a>
## `msf_gif_frame_to_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@MsfGifState` | GIF encoder state for the animation being assembled. † |
| `pixelData` | `@uint8_t` | Frame pixels in RGBA8, or BGRA8 when the library BGRA flag is enabled. † |
| `centiSecondsPerFrame` | `int` | Display duration of this frame in hundredths of a second. † |
| `quality` | `int` | Requested GIF color-quantization quality. † |
| `pitchInBytes` | `int` | Byte distance between consecutive rows of the frame pixels. † |

**LMX result type:** `int`.

```c
int msf_gif_frame_to_file ( MsfGifState * handle , uint8_t * pixelData , int centiSecondsPerFrame , int quality , int pitchInBytes )
```

**Native result:** `int`.

**Call shape [`msf_gif_frame_to_file`](../image.lm2#L72466):**

```lm2
image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

**Implementation in header:** [msf_gif.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-673) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)

Source: [msf_gif.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-177) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434) · [msf_gif.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-177) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:177 (msf_gif: msf_gif_frame_to_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-177) · [LMX adapter: image.lm2:72434](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72434)


<a id="method-capi_5cc2ad6823eafb44"></a>
## `msf_gif_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `MsfGifResult` | The MsfGifResult struct, verbatim as it was returned from `msf_gif_end()`. |

```c
void msf_gif_free ( MsfGifResult result )
```

**Native result:** `void`.

**Call shape [`msf_gif_free`](../image.lm2#L72382):**

```lm2
image\msf_gif\msf_gif_free(input_result)
```

**Implementation in header:** [msf_gif.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-659) · [LMX adapter: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72378)

Source: [msf_gif.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-146) · [LMX adapter: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72378) · [msf_gif.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-149) · [LMX adapter: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72378)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [C source: msf_gif.h:149 (msf_gif: msf_gif_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-149) · [LMX adapter: image.lm2:72378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fimage.lm2&lang=en#line-72378)
