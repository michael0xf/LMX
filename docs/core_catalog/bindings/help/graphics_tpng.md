# graphics:tpng — method reference

Pinned source version: `v1.0`. License: MIT including tinfl notices.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rawData` | `const_uint8_t_ptr` | Encoded PNG data to decode to RGBA pixels. † |
| `rawSize` | `uint32_t` | Length of the encoded PNG data in bytes. † |
| `w` | `@uint32_t` | Result location for the decoded image width. † |
| `h` | `@uint32_t` | Result location for the decoded image height. † |

**LMX result type:** `@uint8_t`.

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

**Native result:** `uint8_t *`.

**Call shape [`tpng_get_rgba`](../image.lm2#L83306):**

```lm2
image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tpng.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

Source: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45) · [tpng.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tpng/tpng.h#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: tpng: tpng_get_rgba](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)
