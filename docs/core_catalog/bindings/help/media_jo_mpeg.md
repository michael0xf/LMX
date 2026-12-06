# media:jo_mpeg — method reference

Pinned source version: `1.03 (2024-08-15)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_4b1df25f0240a045"></a>
## `jo_write_mpeg`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fp` | `FILE *` | Parameter of the source C declaration. |
| `rgbx` | `const unsigned char *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `fps` | `int` | Parameter of the source C declaration. |

```c
extern void jo_write_mpeg ( FILE * fp , const unsigned char * rgbx , int width , int height , int fps )
```

To get a header file for this, either cut and paste the header, or create jo_mpeg.h, #define JO_MPEG_HEADER_FILE_ONLY, and then include jo_mpeg.c from it.

Returns false on failure

**Native result:** `void`.

**Call shape:**

```lm2
video\jo_mpeg\jo_write_mpeg(fp := input_fp; rgbx := input_rgbx; width := input_width; height := input_height; fps := input_fps)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_mpeg.cpp:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L39) · [jo_mpeg.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_mpeg/jo_mpeg.cpp#L44)
