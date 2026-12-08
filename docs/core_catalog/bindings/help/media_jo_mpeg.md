# media:jo_mpeg — method reference

Pinned source version: `1.03 (2024-08-15)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_4b1df25f0240a045"></a>
## `jo_write_mpeg`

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

To get a header file for this, either cut and paste the header, or create jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, and then include jo_mpeg.c from it.

Returns false on failure

**Native result:** `void`.

**Call shape [`jo_write_mpeg`](../video.lm2#L2336):**

```lm2
video\jo_mpeg\jo_write_mpeg(input_fp input_rgbx input_width input_height input_fps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: MPEG-1](https://en.wikipedia.org/wiki/MPEG-1) · [Author's source: jo_mpeg](https://www.jonolick.com/code.html)
