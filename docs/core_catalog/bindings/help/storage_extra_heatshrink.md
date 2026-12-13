# storage_extra:heatshrink — method reference

Pinned source version: `0.4.1`. License: ISC.

<a id="example"></a>
## LMX example · `heatshrink_decoder_finish`

A Heatshrink decoder with window and lookahead settings 8 and 4 has received hexadecimal bytes `A0 80` encoding A. Check for completion before collecting output.

```lm2
PendingOutput:
    @archive\heatshrink\heatshrink_decoder: decoder
    return: archive\heatshrink\HSD_finish_res
    run:
        return: archive\heatshrink\heatshrink_decoder_finish(decoder)
```

Code `MORE` (1) means data remains. Collect it with `heatshrink_decoder_poll` before checking again.

[`heatshrink_decoder_finish`](#method-capi_0789c79a656d9661)

## Practical examples

- [Compress repeated data with heatshrink streams](#scenario-more_data_heatshrink_roundtrip)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_480f41f89effe56e"></a>
## `heatshrink_decoder_alloc`

Allocate a decoder with an input buffer of INPUT_BUFFER_SIZE bytes, an expansion buffer size of 2^WINDOW_SZ2, and a lookahead size of 2^lookahead_sz2. (The window buffer and lookahead sizes must match the settings used when the data was compressed.) Returns NULL on error.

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

**Native result:** `heatshrink_decoder *`.

**Call shape [`heatshrink_decoder_alloc`](../archive.lm2#L181):**

```lm2
archive\heatshrink\heatshrink_decoder_alloc(input_input_buffer_size input_expansion_buffer_sz2 input_lookahead_sz2)
```

**C implementation:** [heatshrink_decoder.c:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-49)

Source: [heatshrink_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-70) · [LMX adapter: archive.lm2:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-169) · [heatshrink_decoder.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-75) · [LMX adapter: archive.lm2:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-169) · [heatshrink_decoder.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-70) · [LMX adapter: archive.lm2:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-169)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:75 (heatshrink: heatshrink_decoder_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-75) · [LMX adapter: archive.lm2:169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-169)


<a id="method-capi_0789c79a656d9661"></a>
## `heatshrink_decoder_finish`

Notify the dencoder that the input stream is finished. If the return value is HSDR_FINISH_MORE, there is still more output, so call heatshrink_decoder_poll and repeat.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

**LMX result type:** `HSD_finish_res`.

```c
HSD_finish_res heatshrink_decoder_finish ( heatshrink_decoder * hsd )
```

**Native result:** `HSD_finish_res`.

**Call shape [`heatshrink_decoder_finish`](../archive.lm2#L194):**

```lm2
archive\heatshrink\heatshrink_decoder_finish(input_hsd)
```

**C implementation:** [heatshrink_decoder.c:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-337)

Source: [heatshrink_decoder.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-95) · [LMX adapter: archive.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-186) · [heatshrink_decoder.h:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-98) · [LMX adapter: archive.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-186) · [heatshrink_decoder.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-95) · [LMX adapter: archive.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-186)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:98 (heatshrink: heatshrink_decoder_finish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-98) · [LMX adapter: archive.lm2:186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-186)


<a id="method-capi_2da6e039ce6421d0"></a>
## `heatshrink_decoder_free`

Free a decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

```c
void heatshrink_decoder_free ( heatshrink_decoder * hsd )
```

**Native result:** `void`.

**Call shape [`heatshrink_decoder_free`](../archive.lm2#L204):**

```lm2
archive\heatshrink\heatshrink_decoder_free(input_hsd)
```

**C implementation:** [heatshrink_decoder.c:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-72)

Source: [heatshrink_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-78) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198) · [heatshrink_decoder.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-79) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198) · [heatshrink_decoder.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-78) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:79 (heatshrink: heatshrink_decoder_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-79) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198)


<a id="method-capi_e0f2a470998dfc9c"></a>
## `heatshrink_decoder_poll`

Poll for output from the decoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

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

**Native result:** `HSD_poll_res`.

**Call shape [`heatshrink_decoder_poll`](../archive.lm2#L127):**

```lm2
archive\heatshrink\heatshrink_decoder_poll(input_hsd input_out_buf input_out_buf_size input_output_size)
```

**C implementation:** [heatshrink_decoder.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-135)

Source: [heatshrink_decoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-113) · [heatshrink_decoder.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-92) · [LMX adapter: archive.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-113) · [heatshrink_decoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-113)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:92 (heatshrink: heatshrink_decoder_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-92) · [LMX adapter: archive.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-113)


<a id="method-capi_b285215ebad18dbd"></a>
## `heatshrink_decoder_reset`

Reset a decoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hsd` | `@heatshrink_decoder` | Decompression state: sliding-window history, buffered compressed input and current decoding position. † |

```c
void heatshrink_decoder_reset ( heatshrink_decoder * hsd )
```

**Native result:** `void`.

**Call shape [`heatshrink_decoder_reset`](../archive.lm2#L211):**

```lm2
archive\heatshrink\heatshrink_decoder_reset(input_hsd)
```

**C implementation:** [heatshrink_decoder.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-80)

Source: [heatshrink_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-82) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198) · [heatshrink_decoder.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198) · [heatshrink_decoder.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-82) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:83 (heatshrink: heatshrink_decoder_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-198)


<a id="method-capi_91ccb88d82ec9ee1"></a>
## `heatshrink_decoder_sink`

Sink at most SIZE bytes from IN_BUF into the decoder. *INPUT_SIZE is set to indicate how many bytes were actually sunk (in case a buffer was filled).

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

**Native result:** `HSD_sink_res`.

**Call shape [`heatshrink_decoder_sink`](../archive.lm2#L109):**

```lm2
archive\heatshrink\heatshrink_decoder_sink(input_hsd input_in_buf input_size input_input_size)
```

<details>
<summary>Details from the library documentation</summary>

Copy SIZE bytes into the decoder's input buffer, if it will fit.

</details>

**C implementation:** [heatshrink_decoder.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-95)

Source: [heatshrink_decoder.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-94) · [heatshrink_decoder.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-85) · [LMX adapter: archive.lm2:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-95) · [heatshrink_decoder.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-95) · [heatshrink_decoder.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.c&lang=en#line-94) · [heatshrink_decoder.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-85) · [LMX adapter: archive.lm2:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-95)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_decoder.h:87 (heatshrink: heatshrink_decoder_sink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_decoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:95](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-95)


<a id="method-capi_fd628a7f774b29bc"></a>
## `heatshrink_encoder_alloc`

Allocate a new encoder struct and its buffers. Returns NULL on error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `window_sz2` | `uint8_t` | Base-2 logarithm of the sliding-window buffer size in bytes. † |
| `lookahead_sz2` | `uint8_t` | Base-2 logarithm of the lookahead match length used by the compression format. † |

**LMX result type:** `@heatshrink_encoder`.

```c
heatshrink_encoder * heatshrink_encoder_alloc ( uint8_t window_sz2 , uint8_t lookahead_sz2 )
```

**Native result:** `heatshrink_encoder *`.

**Call shape [`heatshrink_encoder_alloc`](../archive.lm2#L254):**

```lm2
archive\heatshrink\heatshrink_encoder_alloc(input_window_sz2 input_lookahead_sz2)
```

**C implementation:** [heatshrink_encoder.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-70)

Source: [heatshrink_encoder.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-81) · [LMX adapter: archive.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-246) · [heatshrink_encoder.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-246) · [heatshrink_encoder.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-81) · [LMX adapter: archive.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-246)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:83 (heatshrink: heatshrink_encoder_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-83) · [LMX adapter: archive.lm2:246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-246)


<a id="method-capi_b8588be1a24e967b"></a>
## `heatshrink_encoder_finish`

Notify the encoder that the input stream is finished. If the return value is HSER_FINISH_MORE, there is still more output, so call heatshrink_encoder_poll and repeat.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

**LMX result type:** `HSE_finish_res`.

```c
HSE_finish_res heatshrink_encoder_finish ( heatshrink_encoder * hse )
```

**Native result:** `HSE_finish_res`.

**Call shape [`heatshrink_encoder_finish`](../archive.lm2#L224):**

```lm2
archive\heatshrink\heatshrink_encoder_finish(input_hse)
```

**C implementation:** [heatshrink_encoder.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-252)

Source: [heatshrink_encoder.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-104) · [LMX adapter: archive.lm2:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-216) · [heatshrink_encoder.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-107) · [LMX adapter: archive.lm2:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-216) · [heatshrink_encoder.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-104) · [LMX adapter: archive.lm2:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-216)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:107 (heatshrink: heatshrink_encoder_finish)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-107) · [LMX adapter: archive.lm2:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-216)


<a id="method-capi_8d6e64b00066c6c1"></a>
## `heatshrink_encoder_free`

Free an encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

```c
void heatshrink_encoder_free ( heatshrink_encoder * hse )
```

**Native result:** `void`.

**Call shape [`heatshrink_encoder_free`](../archive.lm2#L234):**

```lm2
archive\heatshrink\heatshrink_encoder_free(input_hse)
```

**C implementation:** [heatshrink_encoder.c:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-106)

Source: [heatshrink_encoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-86) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228) · [heatshrink_encoder.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228) · [heatshrink_encoder.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-86) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:87 (heatshrink: heatshrink_encoder_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-87) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228)


<a id="method-capi_856c4373ec4ffde1"></a>
## `heatshrink_encoder_poll`

Poll for output from the encoder, copying at most OUT_BUF_SIZE bytes into OUT_BUF (setting *OUTPUT_SIZE to the actual amount copied).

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

**Native result:** `HSE_poll_res`.

**Call shape [`heatshrink_encoder_poll`](../archive.lm2#L164):**

```lm2
archive\heatshrink\heatshrink_encoder_poll(input_hse input_out_buf input_out_buf_size input_output_size)
```

**C implementation:** [heatshrink_encoder.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-190)

Source: [heatshrink_encoder.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-99) · [LMX adapter: archive.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-150) · [heatshrink_encoder.h:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-101) · [LMX adapter: archive.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-150) · [heatshrink_encoder.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-99) · [LMX adapter: archive.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-150)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:101 (heatshrink: heatshrink_encoder_poll)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-101) · [LMX adapter: archive.lm2:150](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-150)


<a id="method-capi_4f059dbaf5fcefb3"></a>
## `heatshrink_encoder_reset`

Reset an encoder.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hse` | `@heatshrink_encoder` | Compression state: sliding-window history, pending input and current match/bit-output state. † |

```c
void heatshrink_encoder_reset ( heatshrink_encoder * hse )
```

**Native result:** `void`.

**Call shape [`heatshrink_encoder_reset`](../archive.lm2#L241):**

```lm2
archive\heatshrink\heatshrink_encoder_reset(input_hse)
```

**C implementation:** [heatshrink_encoder.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-118)

Source: [heatshrink_encoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228) · [heatshrink_encoder.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-91) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228) · [heatshrink_encoder.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-90) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:91 (heatshrink: heatshrink_encoder_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-91) · [LMX adapter: archive.lm2:228](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-228)


<a id="method-capi_658a875594e807c2"></a>
## `heatshrink_encoder_sink`

Sink up to SIZE bytes from IN_BUF into the encoder. INPUT_SIZE is set to the number of bytes actually sunk (in case a buffer was filled.).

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

**Native result:** `HSE_sink_res`.

**Call shape [`heatshrink_encoder_sink`](../archive.lm2#L146):**

```lm2
archive\heatshrink\heatshrink_encoder_sink(input_hse input_in_buf input_size input_input_size)
```

**C implementation:** [heatshrink_encoder.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.c&lang=en#line-137)

Source: [heatshrink_encoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-93) · [LMX adapter: archive.lm2:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-132) · [heatshrink_encoder.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-96) · [LMX adapter: archive.lm2:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-132) · [heatshrink_encoder.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-93) · [LMX adapter: archive.lm2:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-132)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Lempel–Ziv–Storer–Szymanski](https://en.wikipedia.org/wiki/Lempel%E2%80%93Ziv%E2%80%93Storer%E2%80%93Szymanski) · [C source: heatshrink_encoder.h:96 (heatshrink: heatshrink_encoder_sink)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fheatshrink%2Fheatshrink_encoder.h&lang=en#line-96) · [LMX adapter: archive.lm2:132](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Farchive.lm2&lang=en#line-132)

<a id="scenario-more_data_heatshrink_roundtrip"></a>
**Compress repeated data with heatshrink streams**

Feed 32 bytes of repeated text to an encoder with a 256-byte window. Finishing input and polling output are separate operations; keep polling until all output is collected.

```lm3
include: "../bindings/archive.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_heatshrink.lm2"

HeatshrinkRoundtrip:
    return: int
    run:
        []char: input := "abababababababababababababababab\0"
        [64]uint8_t: compressed
        [64]uint8_t: restored
        @archive\heatshrink\heatshrink_encoder: encoder := archive\heatshrink_encoder_alloc(8, 4)
        @archive\heatshrink\heatshrink_decoder: decoder := archive\heatshrink_decoder_alloc(64, 8, 4)
        size_t: accepted
        size_t: produced
        size_t: encoded := 0
        size_t: decoded := 0
        int: finished := 0
        Standard\assert(encoder != 0 && decoder != 0)
        Standard\assert(archive\heatshrink_encoder_sink(encoder, (cast: (@uint8_t) @input[0]), 32, @accepted) = HeatshrinkNative\HSER_SINK_OK() && accepted = 32)
        while: !finished
            archive\heatshrink\HSE_finish_res: finish := archive\heatshrink_encoder_finish(encoder)
            Standard\assert(finish >= 0)
            archive\heatshrink\HSE_poll_res: poll := HeatshrinkNative\HSER_POLL_MORE()
            while: poll = HeatshrinkNative\HSER_POLL_MORE()
                Standard\assert(encoded < 64)
                poll := archive\heatshrink_encoder_poll(encoder, @compressed[encoded], 64 - encoded, @produced)
                Standard\assert(poll >= 0)
                encoded := encoded + produced
            finished := finish = HeatshrinkNative\HSER_FINISH_DONE()
        Standard\assert(encoded < 32)
        Standard\assert(archive\heatshrink_decoder_sink(decoder, @compressed[0], encoded, @accepted) = HeatshrinkNative\HSDR_SINK_OK() && accepted = encoded)
        archive\heatshrink\HSD_poll_res: decodePoll := HeatshrinkNative\HSDR_POLL_MORE()
        while: decodePoll = HeatshrinkNative\HSDR_POLL_MORE()
            Standard\assert(decoded < 64)
            decodePoll := archive\heatshrink_decoder_poll(decoder, @restored[decoded], 64 - decoded, @produced)
            Standard\assert(decodePoll >= 0)
            decoded := decoded + produced
        Standard\assert(archive\heatshrink_decoder_finish(decoder) = HeatshrinkNative\HSDR_FINISH_DONE())
        Standard\assert(decoded = 32 && Standard\memcmp(@input[0], @restored[0], 32) = 0)
        archive\heatshrink_decoder_free(decoder)
        archive\heatshrink_encoder_free(encoder)
        Standard\puts("heatshrink: compressed and restored 32 bytes")
        return: 0
```

The compressed representation is shorter than the input and a decoder with matching parameters restores all 32 bytes. Each call checks accepted or produced byte counts and remaining buffer space.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_heatshrink_roundtrip.lm3&lang=en&ref=main#line-1)
