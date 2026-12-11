# media:jo_mpeg — method reference

Pinned source version: `1.03 (2024-08-15)`. License: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## LMX example · `jo_write_mpeg`

Open a fresh binary output file. For a 16 × 16 black frame supply 1024 zero bytes, four bytes per RGBX pixel. Set 30 frames per second.

```lm2
BlackVideoFrame:
    @FILE: file
    const_uchar_ptr: pixels
    run:
        int: width 16
        int: height 16
        int: fps 30
        video\jo_mpeg\jo_write_mpeg(file pixels width height fps)
```

The file receives one MPEG frame. The function has no return value, so inspect the output stream for write errors.

[`jo_write_mpeg`](#method-capi_4b1df25f0240a045)

## Practical examples

- [Encode a short grey MPEG-1 clip](#scenario-more_systems_mpeg_gray_clip)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_4b1df25f0240a045"></a>
## `jo_write_mpeg`

To get a header file for this, either cut and paste the header, or create jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, and then include jo_mpeg.c from it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@FILE` | C file stream used by the operation. † |
| `rgbx` | `const_uchar_ptr` | Input frame pixels stored as four bytes per pixel with red, green and blue followed by an unused byte. † |
| `width` | `int` | Input frame width in pixels. † |
| `height` | `int` | Input frame height in pixels. † |
| `fps` | `int` | Requested MPEG video frame rate in frames per second. † |

```c
extern void jo_write_mpeg ( FILE * fp , const unsigned char * rgbx , int width , int height , int fps )
```

**Native result:** `void`.

**Call shape [`jo_write_mpeg`](../video.lm2#L2336):**

```lm2
video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
```

<details>
<summary>Details from the library documentation</summary>

Returns false on failure

</details>

Source: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Author's source: jo_mpeg](https://www.jonolick.com/code.html)

<a id="scenario-more_systems_mpeg_gray_clip"></a>
**Encode a short grey MPEG-1 clip**

Write four grey 16 × 16 RGBX frames at 25 frames per second, then give the temporary file to the low-level pl_mpeg video decoder.

```lm3
include: "../bindings/video.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMpegGrayClip:
    return: int
    run:
        [1024]uchar: pixels
        [768]uchar: rgb
        int: i 0
        while: i < 256
            pixels[4 * i] := 128
            pixels[4 * i + 1] := 128
            pixels[4 * i + 2] := 128
            pixels[4 * i + 3] := 255
            i += 1
        @Standard\File: file Standard\tmpfile()
        Standard\assert(file != 0)
        int: n 0
        while: n < 4
            video\jo_mpeg\jo_write_mpeg(file @pixels[0] 16 16 25)
            n += 1
        Standard\assert(Standard\fflush(file) = 0)
        Standard\rewind(file)
        @video\pl_mpeg\plm_buffer_t: buffer video\pl_mpeg\plm_buffer_create_with_file(file 0)
        Standard\assert(buffer != 0)
        @video\pl_mpeg\plm_video_t: decoder video\pl_mpeg\plm_video_create_with_buffer(buffer 1)
        Standard\assert(decoder != 0)
        video\pl_mpeg\plm_video_set_no_delay(decoder 1)
        n := 0
        while: n < 4
            @video\pl_mpeg\plm_frame_t: frame video\pl_mpeg\plm_video_decode(decoder)
            Standard\assert(frame != 0 && frame\width = 16 && frame\height = 16)
            Standard\assert(video\pl_mpeg\plm_video_get_framerate(decoder) = 25.0)
            video\pl_mpeg\plm_frame_to_rgb(frame @rgb[0] 48)
            i := 0
            while: i < 768
                Standard\assert(rgb[i] >= 126 && rgb[i] <= 130)
                i += 1
            n += 1
        Standard\assert(video\pl_mpeg\plm_video_decode(decoder) = 0)
        video\pl_mpeg\plm_video_destroy(decoder)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\puts("MPEG-1: 4 grey 16x16 frames at 25 fps")
        return: 0
```

The decoder returns four frames with the same dimensions and frame rate. All restored pixel channels are close to 128; a small tolerance allows for lossy compression.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mpeg_gray_clip.lm3&lang=en&ref=main#line-1)
