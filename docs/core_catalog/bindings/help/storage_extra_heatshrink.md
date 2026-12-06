# storage_extra:heatshrink — method reference

Pinned source version: `0.4.1`. License: ISC.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_480f41f89effe56e"></a>
## `heatshrink_decoder_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input_buffer_size` | `uint16_t` | Parameter of the source C declaration. |
| `expansion_buffer_sz2` | `uint8_t` | Parameter of the source C declaration. |
| `lookahead_sz2` | `uint8_t` | Parameter of the source C declaration. |

```c
heatshrink_decoder * heatshrink_decoder_alloc ( uint16_t input_buffer_size , uint8_t expansion_buffer_sz2 , uint8_t lookahead_sz2 )
```

Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

**Native result:** `heatshrink_decoder *`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_alloc(input_buffer_size := input_input_buffer_size; expansion_buffer_sz2 := input_expansion_buffer_sz2; lookahead_sz2 := input_lookahead_sz2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.h:70](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L70) · [heatshrink_decoder.h:75](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L75)


<a id="method-capi_0789c79a656d9661"></a>
## `heatshrink_decoder_finish`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Parameter of the source C declaration. |

```c
HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )
```

Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

**Native result:** `HSD_finish_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_finish(hsd := input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.h:95](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L95) · [heatshrink_decoder.h:98](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L98)


<a id="method-capi_2da6e039ce6421d0"></a>
## `heatshrink_decoder_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Parameter of the source C declaration. |

```c
void heatshrink_decoder_free ( heatshrink_decoder * hsd )
```

Free a decoder.

**Native result:** `void`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_free(hsd := input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.h:78](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L78) · [heatshrink_decoder.h:79](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L79)


<a id="method-capi_e0f2a470998dfc9c"></a>
## `heatshrink_decoder_poll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Parameter of the source C declaration. |
| `out_buf` | `uint8_t *` | Parameter of the source C declaration. |
| `out_buf_size` | `size_t` | Parameter of the source C declaration. |
| `output_size` | `size_t *` | Parameter of the source C declaration. |

```c
HSD_poll_res heatshrink_decoder_poll ( heatshrink_decoder * hsd , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

**Native result:** `HSD_poll_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_poll(hsd := input_hsd; out_buf := input_out_buf; out_buf_size := input_out_buf_size; output_size := input_output_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L90) · [heatshrink_decoder.h:92](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L92)


<a id="method-capi_b285215ebad18dbd"></a>
## `heatshrink_decoder_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Parameter of the source C declaration. |

```c
void heatshrink_decoder_reset ( heatshrink_decoder * hsd )
```

Reset a decoder.

**Native result:** `void`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_reset(hsd := input_hsd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.h:82](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L82) · [heatshrink_decoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L83)


<a id="method-capi_91ccb88d82ec9ee1"></a>
## `heatshrink_decoder_sink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hsd` | `heatshrink_decoder *` | Parameter of the source C declaration. |
| `in_buf` | `uint8_t *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `input_size` | `size_t *` | Parameter of the source C declaration. |

```c
HSD_sink_res heatshrink_decoder_sink ( heatshrink_decoder * hsd , uint8_t * in_buf , size_t size , size_t * input_size )
```

Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

Copy SIZE bytes into the decoder's input buffer, if it will fit.

**Native result:** `HSD_sink_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_decoder_sink(hsd := input_hsd; in_buf := input_in_buf; size := input_size; input_size := input_input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_decoder.c:94](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.c#L94) · [heatshrink_decoder.h:85](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L85) · [heatshrink_decoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_decoder.h#L87)


<a id="method-capi_fd628a7f774b29bc"></a>
## `heatshrink_encoder_alloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `window_sz2` | `uint8_t` | Parameter of the source C declaration. |
| `lookahead_sz2` | `uint8_t` | Parameter of the source C declaration. |

```c
heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )
```

Allocate a new encoder struct and its buffers. Returns NULL on error.

**Native result:** `heatshrink_encoder *`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_alloc(window_sz2 := input_window_sz2; lookahead_sz2 := input_lookahead_sz2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:81](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L81) · [heatshrink_encoder.h:83](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L83)


<a id="method-capi_b8588be1a24e967b"></a>
## `heatshrink_encoder_finish`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Parameter of the source C declaration. |

```c
HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )
```

Notify the encoder that the input stream is finished. If the return value is HSER_FINISH_MORE, there is still more output, so call heatshrink_encoder_poll and repeat.

**Native result:** `HSE_finish_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_finish(hse := input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:104](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L104) · [heatshrink_encoder.h:107](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L107)


<a id="method-capi_8d6e64b00066c6c1"></a>
## `heatshrink_encoder_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Parameter of the source C declaration. |

```c
void heatshrink_encoder_free ( heatshrink_encoder * hse )
```

Free an encoder.

**Native result:** `void`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_free(hse := input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:86](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L86) · [heatshrink_encoder.h:87](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L87)


<a id="method-capi_856c4373ec4ffde1"></a>
## `heatshrink_encoder_poll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Parameter of the source C declaration. |
| `out_buf` | `uint8_t *` | Parameter of the source C declaration. |
| `out_buf_size` | `size_t` | Parameter of the source C declaration. |
| `output_size` | `size_t *` | Parameter of the source C declaration. |

```c
HSE_poll_res heatshrink_encoder_poll ( heatshrink_encoder * hse , uint8_t * out_buf , size_t out_buf_size , size_t * output_size )
```

Poll for output from the encoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

**Native result:** `HSE_poll_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_poll(hse := input_hse; out_buf := input_out_buf; out_buf_size := input_out_buf_size; output_size := input_output_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:99](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L99) · [heatshrink_encoder.h:101](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L101)


<a id="method-capi_4f059dbaf5fcefb3"></a>
## `heatshrink_encoder_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Parameter of the source C declaration. |

```c
void heatshrink_encoder_reset ( heatshrink_encoder * hse )
```

Reset an encoder.

**Native result:** `void`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_reset(hse := input_hse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:90](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L90) · [heatshrink_encoder.h:91](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L91)


<a id="method-capi_658a875594e807c2"></a>
## `heatshrink_encoder_sink`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hse` | `heatshrink_encoder *` | Parameter of the source C declaration. |
| `in_buf` | `uint8_t *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `input_size` | `size_t *` | Parameter of the source C declaration. |

```c
HSE_sink_res heatshrink_encoder_sink ( heatshrink_encoder * hse , uint8_t * in_buf , size_t size , size_t * input_size )
```

Sink up to SIZE bytes from IN_BUF into the encoder. INPUT_SIZE is set to the number of bytes actually sunk (in case a buffer was filled.).

**Native result:** `HSE_sink_res`.

**Call shape:**

```lm2
archive\heatshrink\heatshrink_encoder_sink(hse := input_hse; in_buf := input_in_buf; size := input_size; input_size := input_input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [heatshrink_encoder.h:93](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L93) · [heatshrink_encoder.h:96](https://github.com/atomicobject/heatshrink/blob/7d419e1fa4830d0b919b9b6a91fe2fb786cf3280/heatshrink_encoder.h#L96)
