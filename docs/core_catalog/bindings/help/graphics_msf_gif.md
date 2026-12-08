# graphics:msf_gif — method reference

Pinned source version: `v2.4`. License: MIT OR Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`msf_gif_begin`](../image.lm2#L73087):**

```lm2
image\msf_gif\msf_gif_begin(input_handle input_width input_height)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-560)

Source: [msf_gif.h:114](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L114) · [msf_gif.h:119](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119) · [msf_gif.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L119)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_begin](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L119)


<a id="method-capi_e2465970a924a42c"></a>
## `msf_gif_begin_to_file`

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

TO-FILE FUNCTIONS These functions are equivalent to the ones above, but they write results to a file incrementally, instead of building a buffer in memory. This can result in lower memory usage when saving large gifs, because memory usage is bounded by only the size of a single frame, and is not dependent on the number of frames. There is currently no reason to use these unless you are on a memory-constrained platform. If in doubt about which API to use, for now you should use the normal (non-file) functions above. The signature of MsfGifFileWriteFunc matches fwrite for convenience, so that you can use the C file API like so: FILE * fp = fopen("MyGif.gif", "wb"); msf_gif_begin_to_file(&handle, width, height, (MsfGifFileWriteFunc) fwrite, (void *) fp); msf_gif_frame_to_file(...) msf_gif_end_to_file(&handle); fclose(fp); If you use a custom file write function, you must take care to return the same values that fwrite() would return. Note that all three functions will potentially write to the file.

**Native result:** `int`.

**Call shape [`msf_gif_begin_to_file`](../image.lm2#L73109):**

```lm2
image\msf_gif\msf_gif_begin_to_file(input_handle input_width input_height input_func input_filePointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-667)

Source: [msf_gif.h:162](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L162) · [msf_gif.h:176](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176) · [msf_gif.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L176)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_begin_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L176)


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

**Call shape [`msf_gif_end`](../image.lm2#L73158):**

```lm2
image\msf_gif\msf_gif_end(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-634)

Source: [msf_gif.h:140](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L140) · [msf_gif.h:144](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144) · [msf_gif.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L144)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_end](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L144)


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

**Call shape [`msf_gif_end_to_file`](../image.lm2#L73167):**

```lm2
image\msf_gif\msf_gif_end_to_file(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-684)

Source: [msf_gif.h:178](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178) · [msf_gif.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L178)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_end_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L178)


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

**Call shape [`msf_gif_frame`](../image.lm2#L73137):**

```lm2
image\msf_gif\msf_gif_frame(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-607)

Source: [msf_gif.h:121](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L121) · [msf_gif.h:138](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138) · [msf_gif.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L138)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_frame](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L138)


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

**Call shape [`msf_gif_frame_to_file`](../image.lm2#L73146):**

```lm2
image\msf_gif\msf_gif_frame_to_file(input_handle input_pixelData input_centiSecondsPerFrame input_quality input_pitchInBytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-673)

Source: [msf_gif.h:177](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177) · [msf_gif.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/msf_gif/msf_gif.h#L177)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_frame_to_file](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L177)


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

**Call shape [`msf_gif_free`](../image.lm2#L73062):**

```lm2
image\msf_gif\msf_gif_free(input_result)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [msf_gif.h:659](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmsf_gif%2Fmsf_gif.h&lang=en#line-659)

Source: [msf_gif.h:146](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L146) · [msf_gif.h:149](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Repository: msf_gif: msf_gif_free](https://github.com/notnullnotvoid/msf_gif/blob/f56d744e0962fdf66f89a8c2e1188c69579d1845/msf_gif.h#L149)
