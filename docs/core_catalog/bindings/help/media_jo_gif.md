# media:jo_gif — method reference

Pinned source version: `1.00 (2015-11-03)`. License: LicenseRef-Public-Domain-Jon-Olick.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_b51b879aeb0dccae"></a>
## `jo_gif_end`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `jo_gif_t *` | Parameter of the source C declaration. |

```c
extern void jo_gif_end ( jo_gif_t * gif )
```

gif | the state (returned from jo_gif_start)

**Native result:** `void`.

**Call shape:**

```lm2
image\jo_gif\jo_gif_end(gif := input_gif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L46) · [jo_gif.cpp:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L47)


<a id="method-capi_d0152a072505d0ae"></a>
## `jo_gif_frame`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `gif` | `jo_gif_t *` | Parameter of the source C declaration. |
| `rgba` | `unsigned char *` | Parameter of the source C declaration. |
| `delayCsec` | `short` | Parameter of the source C declaration. |
| `localPalette` | `bool` | Parameter of the source C declaration. |

```c
extern void jo_gif_frame ( jo_gif_t * gif , unsigned char * rgba , short delayCsec , bool localPalette )
```

gif | the state (returned from jo_gif_start) rgba | the pixels delayCsec | amount of time in between frames (in centiseconds) localPalette | true if you want a unique palette generated for this frame (does not effect future frames)

**Native result:** `void`.

**Call shape:**

```lm2
image\jo_gif\jo_gif_frame(gif := input_gif; rgba := input_rgba; delayCsec := input_delayCsec; localPalette := input_localPalette)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L40) · [jo_gif.cpp:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L44)


<a id="method-capi_004a3b6330597532"></a>
## `jo_gif_start`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `filename` | `const char *` | Parameter of the source C declaration. |
| `width` | `short` | Parameter of the source C declaration. |
| `height` | `short` | Parameter of the source C declaration. |
| `repeat` | `short` | Parameter of the source C declaration. |
| `palSize` | `int` | Parameter of the source C declaration. |

```c
extern jo_gif_t jo_gif_start ( const char * filename , short width , short height , short repeat , int palSize )
```

width/height | the same for every frame repeat | 0 = loop forever, 1 = loop once, etc... palSize | must be power of 2 - 1. so, 255 not 256.

**Native result:** `jo_gif_t`.

**Call shape:**

```lm2
image\jo_gif\jo_gif_start(filename := input_filename; width := input_width; height := input_height; repeat := input_repeat; palSize := input_palSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [jo_gif.cpp:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L35) · [jo_gif.cpp:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/jo_gif/jo_gif.cpp#L38)
