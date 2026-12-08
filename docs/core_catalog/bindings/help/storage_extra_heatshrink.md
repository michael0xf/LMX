# storage_extra:heatshrink — method reference

Pinned source version: `0.4.1`. License: ISC.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_480f41f89effe56e"></a>
## `heatshrink_decoder_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input_buffer_size` | `uint16_t` | Capacity of the compressed-input buffer in bytes. † |
| `expansion_buffer_sz2` | `uint8_t` | Base-2 logarithm of the sliding-window buffer size in bytes. † |
| `lookahead_sz2` | `uint8_t` | Base-2 logarithm of the lookahead match length used by the compression format. † |

**LMX result type:** `@heatshrink_decoder`.

```c
heatshrink_decoder * heatshrink_decoder_alloc ( uint16_t input_buffer_size , uint8_t expansion_buffer_sz2 , uint8_t lookahead_sz2 )
```

Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

**Native result:** `heatshrink_decoder *`.

**Call shape [`heatshrink_decoder_alloc`](../archive.lm2#L177):**

```lm2
archive\heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-49)

Source: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75) · [heatshrink_decoder.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L70)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_alloc](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)


<a id="method-capi_0789c79a656d9661"></a>
## `heatshrink_decoder_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

**LMX result type:** `HSD_finish_res`.

```c
HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )
```

Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

**Native result:** `HSD_finish_res`.

**Call shape [`heatshrink_decoder_finish`](../archive.lm2#L189):**

```lm2
archive\heatshrink\heatshrink_decoder_finish(input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-337)

Source: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98) · [heatshrink_decoder.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L95)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_finish](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)


<a id="method-capi_2da6e039ce6421d0"></a>
## `heatshrink_decoder_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

```c
void heatshrink_decoder_free ( heatshrink_decoder * hsd )
```

Free a decoder.

**Native result:** `void`.

**Call shape [`heatshrink_decoder_free`](../archive.lm2#L198):**

```lm2
archive\heatshrink\heatshrink_decoder_free(input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-72)

Source: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79) · [heatshrink_decoder.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L78)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_free](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)


<a id="method-capi_e0f2a470998dfc9c"></a>
## `heatshrink_decoder_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |
| `out_buf` | `@uint8_t` | Destination buffer for the next produced compressed or decompressed bytes. † |
| `out_buf_size` | `size_t` | Length or extent of the data referenced by `out_buf`. † |
| `output_size` | `@size_t` | Receives the number of bytes actually written to the destination buffer. † |

**LMX result type:** `HSD_poll_res`.

```c
HSD_poll_res heatshrink_decoder_poll ( heatshrink_decoder * hsd , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

**Native result:** `HSD_poll_res`.

**Call shape [`heatshrink_decoder_poll`](../archive.lm2#L125):**

```lm2
archive\heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-135)

Source: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92) · [heatshrink_decoder.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L90)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_poll](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)


<a id="method-capi_b285215ebad18dbd"></a>
## `heatshrink_decoder_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

```c
void heatshrink_decoder_reset ( heatshrink_decoder * hsd )
```

Reset a decoder.

**Native result:** `void`.

**Call shape [`heatshrink_decoder_reset`](../archive.lm2#L204):**

```lm2
archive\heatshrink\heatshrink_decoder_reset(input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-80)

Source: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83) · [heatshrink_decoder.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L82)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_reset](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)


<a id="method-capi_91ccb88d82ec9ee1"></a>
## `heatshrink_decoder_sink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |
| `in_buf` | `@uint8_t` | Bytes supplied to the compressor or decompressor as the next input chunk. † |
| `size` | `size_t` | Number of input bytes offered in this sink call. † |
| `input_size` | `@size_t` | Receives the number of input bytes actually consumed. † |

**LMX result type:** `HSD_sink_res`.

```c
HSD_sink_res heatshrink_decoder_sink ( heatshrink_decoder * hsd , uint8_t * in_buf , size_t size , size_t * input_size )
```

Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

Copy SIZE bytes into the decoder's input buffer, if it will fit.

**Native result:** `HSD_sink_res`.

**Call shape [`heatshrink_decoder_sink`](../archive.lm2#L108):**

```lm2
archive\heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_decoder.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-95)

Source: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85) · [heatshrink_decoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87) · [heatshrink_decoder.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_decoder.h#L85)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_decoder_sink](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87)


<a id="method-capi_fd628a7f774b29bc"></a>
## `heatshrink_encoder_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `window_sz2` | `uint8_t` | Base-2 logarithm of the sliding-window buffer size in bytes. † |
| `lookahead_sz2` | `uint8_t` | Base-2 logarithm of the lookahead match length used by the compression format. † |

**LMX result type:** `@heatshrink_encoder`.

```c
heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )
```

Allocate a new encoder struct and its buffers. Returns NULL on error.

**Native result:** `heatshrink_encoder *`.

**Call shape [`heatshrink_encoder_alloc`](../archive.lm2#L244):**

```lm2
archive\heatshrink\heatshrink_encoder_alloc(input_window_sz2 input_lookahead_sz2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-70)

Source: [heatshrink_encoder.h:81](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L81) · [heatshrink_encoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L83) · [heatshrink_encoder.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L81)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_alloc](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L83)


<a id="method-capi_b8588be1a24e967b"></a>
## `heatshrink_encoder_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

**LMX result type:** `HSE_finish_res`.

```c
HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )
```

Notify the encoder that the input stream is finished. If the return value is HSER_FINISH_MORE, there is still more output, so call heatshrink_encoder_poll and repeat.

**Native result:** `HSE_finish_res`.

**Call shape [`heatshrink_encoder_finish`](../archive.lm2#L216):**

```lm2
archive\heatshrink\heatshrink_encoder_finish(input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-252)

Source: [heatshrink_encoder.h:104](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L104) · [heatshrink_encoder.h:107](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L107) · [heatshrink_encoder.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L104)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_finish](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L107)


<a id="method-capi_8d6e64b00066c6c1"></a>
## `heatshrink_encoder_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

```c
void heatshrink_encoder_free ( heatshrink_encoder * hse )
```

Free an encoder.

**Native result:** `void`.

**Call shape [`heatshrink_encoder_free`](../archive.lm2#L225):**

```lm2
archive\heatshrink\heatshrink_encoder_free(input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-106)

Source: [heatshrink_encoder.h:86](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L86) · [heatshrink_encoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L87) · [heatshrink_encoder.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L86)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_free](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L87)


<a id="method-capi_856c4373ec4ffde1"></a>
## `heatshrink_encoder_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |
| `out_buf` | `@uint8_t` | Destination buffer for the next produced compressed or decompressed bytes. † |
| `out_buf_size` | `size_t` | Length or extent of the data referenced by `out_buf`. † |
| `output_size` | `@size_t` | Receives the number of bytes actually written to the destination buffer. † |

**LMX result type:** `HSE_poll_res`.

```c
HSE_poll_res heatshrink_encoder_poll ( heatshrink_encoder * hse , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Poll for output from the encoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

**Native result:** `HSE_poll_res`.

**Call shape [`heatshrink_encoder_poll`](../archive.lm2#L160):**

```lm2
archive\heatshrink\heatshrink_encoder_poll(input_hse input_out_buf input_out_buf_size input_output_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-190)

Source: [heatshrink_encoder.h:99](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L99) · [heatshrink_encoder.h:101](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L101) · [heatshrink_encoder.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L99)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_poll](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L101)


<a id="method-capi_4f059dbaf5fcefb3"></a>
## `heatshrink_encoder_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

```c
void heatshrink_encoder_reset ( heatshrink_encoder * hse )
```

Reset an encoder.

**Native result:** `void`.

**Call shape [`heatshrink_encoder_reset`](../archive.lm2#L231):**

```lm2
archive\heatshrink\heatshrink_encoder_reset(input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-118)

Source: [heatshrink_encoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L90) · [heatshrink_encoder.h:91](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L91) · [heatshrink_encoder.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L90)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_reset](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L91)


<a id="method-capi_658a875594e807c2"></a>
## `heatshrink_encoder_sink`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |
| `in_buf` | `@uint8_t` | Bytes supplied to the compressor or decompressor as the next input chunk. † |
| `size` | `size_t` | Number of input bytes offered in this sink call. † |
| `input_size` | `@size_t` | Receives the number of input bytes actually consumed. † |

**LMX result type:** `HSE_sink_res`.

```c
HSE_sink_res heatshrink_encoder_sink ( heatshrink_encoder * hse , uint8_t * in_buf , size_t size , size_t * input_size )
```

Sink up to SIZE bytes from IN_BUF into the encoder. INPUT_SIZE is set to the number of bytes actually sunk (in case a buffer was filled.).

**Native result:** `HSE_sink_res`.

**Call shape [`heatshrink_encoder_sink`](../archive.lm2#L143):**

```lm2
archive\heatshrink\heatshrink_encoder_sink(input_hse input_in_buf input_size input_input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [heatshrink_encoder.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-137)

Source: [heatshrink_encoder.h:93](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L93) · [heatshrink_encoder.h:96](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L96) · [heatshrink_encoder.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/heatshrink/heatshrink_encoder.h#L93)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [Repository: heatshrink: heatshrink_encoder_sink](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L96)
