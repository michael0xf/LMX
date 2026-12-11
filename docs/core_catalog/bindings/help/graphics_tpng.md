# graphics:tpng — method reference

Pinned source version: `v1.0`. License: MIT including tinfl notices.

<a id="example"></a>
## LMX example · `tpng_get_rgba`

Supply eight zero bytes in place of a PNG signature. Initialize the width and height outputs to 99.

```lm2
TryPng:
    const_uint8_t_ptr: signature
    @uint32_t: width
    @uint32_t: height
    return: @uint8_t
    run:
        uint32_t: size 8
        return: image\tpng\tpng_get_rgba(signature size width height)
```

The decoder returns a null pointer and clears both dimensions. Sizes from an earlier image cannot leak into the result.

[`tpng_get_rgba`](#method-capi_fccffc9fb2add23b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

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

**Native result:** `uint8_t *`.

**Call shape [`tpng_get_rgba`](../image.lm2#L83306):**

```lm2
image\tpng\tpng_get_rgba(input_rawData input_rawSize input_w input_h)
```

**C implementation:** [tpng.c:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftpng%2Ftpng.c&lang=en#line-262)

Source: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45) · [tpng.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tpng/tpng.h#L45)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PNG](https://en.wikipedia.org/wiki/PNG) · [Repository: tpng: tpng_get_rgba](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)
