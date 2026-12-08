# media:jo_gif — method reference

Pinned source version: `1.00 (2015-11-03)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@jo_gif_t` | GIF output state holding the file, shared palette and animation dimensions. † |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

gif | the state (returned from jo_gif_start)

**Native result:** `void`.

**Call shape [`jo_gif_end`](../image.lm2#L67072):**

```lm2
image\jo_gif\jo_gif_end(input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@jo_gif_t` | GIF output state holding the file, shared palette and animation dimensions. † |
| `rgba` | `@uchar` | Frame pixel array in interleaved red, green, blue and alpha byte order. † |
| `delayCsec` | `short` | Display delay for this frame in hundredths of a second. † |
| `localPalette` | `native_bool` | True generates a palette specific to this frame without replacing palettes used by later frames. † |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

gif | the state (returned from jo_gif_start) rgba | the pixels delayCsec | amount of time in between frames (in centiseconds) localPalette | true if you want a unique palette generated for this frame (does not effect future frames)

**Native result:** `void`.

**Call shape [`jo_gif_frame`](../image.lm2#L67062):**

```lm2
image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `width` | `short` | Width in pixels shared by all animation frames. † |
| `height` | `short` | Height in pixels shared by all animation frames. † |
| `repeat` | `short` | Animation repeat count; zero requests indefinite looping. † |
| `palSize` | `int` | Palette size parameter encoded as a power of two minus one, such as 255 for 256 colors. † |

**LMX result type:** `jo_gif_t`.

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

width/height | the same for every frame repeat | 0 = loop forever, 1 = loop once, etc... palSize | must be power of 2 - 1. so, 255 not 256.

**Native result:** `jo_gif_t`.

**Call shape [`jo_gif_start`](../image.lm2#L67044):**

```lm2
image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)
