# media:jo_gif — method reference

Pinned source version: `1.00 (2015-11-03)`. License: LicenseRef-Public-Domain-Jon-Olick.

<a id="example"></a>
## LMX example · `jo_gif_start`

Supply a new GIF filename as a C string. Start a 16 × 16 image with 32 colours. Repeat count zero requests continuous looping.

```lm2
CreateSmallGif:
    const_char_ptr: filename
    return: image\jo_gif\jo_gif_t
    run:
        short: width 16
        short: height 16
        short: repeat 0
        int: colors 32
        return: image\jo_gif\jo_gif_start(filename width height repeat colors)
```

The result holds the writer state. Check `fp`, add a frame with `jo_gif_frame` and finish the file with `jo_gif_end`.

[`jo_gif_start`](#method-capi_004a3b6330597532)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

gif | the state (returned from jo_gif_start)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `gif` | `@jo_gif_t` | GIF output state holding the file, shared palette and animation dimensions. † |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

**Native result:** `void`.

**Call shape [`jo_gif_end`](../image.lm2#L67072):**

```lm2
image\jo_gif\jo_gif_end(input_gif)
```

Source: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

gif | the state (returned from jo_gif_start) rgba | the pixels delayCsec | amount of time in between frames (in centiseconds) localPalette | true if you want a unique palette generated for this frame (does not effect future frames)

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

**Native result:** `void`.

**Call shape [`jo_gif_frame`](../image.lm2#L67062):**

```lm2
image\jo_gif\jo_gif_frame(input_gif input_rgba input_delayCsec input_localPalette)
```

Source: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

width/height | the same for every frame repeat | 0 = loop forever, 1 = loop once, etc... palSize | must be power of 2 - 1. so, 255 not 256.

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

**Native result:** `jo_gif_t`.

**Call shape [`jo_gif_start`](../image.lm2#L67044):**

```lm2
image\jo_gif\jo_gif_start(input_filename input_width input_height input_repeat input_palSize)
```

Source: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: GIF](https://en.wikipedia.org/wiki/GIF) · [Author's source: jo_gif](https://www.jonolick.com/code.html)
