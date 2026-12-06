# graphics:tpng — method reference

Pinned source version: `v1.0`. License: MIT including tinfl notices.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_fccffc9fb2add23b"></a>
## `tpng_get_rgba`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rawData` | `const uint8_t *` | Parameter of the source C declaration. |
| `rawSize` | `uint32_t` | Parameter of the source C declaration. |
| `w` | `uint32_t *` | Parameter of the source C declaration. |
| `h` | `uint32_t *` | Parameter of the source C declaration. |

```c
uint8_t * tpng_get_rgba ( const uint8_t * rawData , uint32_t rawSize , uint32_t * w , uint32_t * h )
```

Returns a raw data buffer containing 32-bit RGBA data buffer. Must be freed.

**Native result:** `uint8_t *`.

**Call shape:**

```lm2
image\tpng\tpng_get_rgba(rawData := input_rawData; rawSize := input_rawSize; w := input_w; h := input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tpng.h:43](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L43) · [tpng.h:45](https://github.com/jcorks/tPNG/blob/6fed937e35b17fb888f9b14461a55641dac972be/tpng.h#L45)
