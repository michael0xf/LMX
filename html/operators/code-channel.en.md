# Error-correcting codes

Error-correcting codes — the libcorrect library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code\channel`.

Encoding adds redundancy that lets a decoder detect and correct transmission errors. Choose the code parameters and create its working state, then encode or decode blocks; size queries help allocate the output array.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcorrect | [Help](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L7) | Convolutional and Reed-Solomon error-correcting codes plus compatibility helpers. |

## Contents

- [Encoding](#purpose-encoding)
- [Decoding and error correction](#purpose-decoding)
- [Code parameters and workspace](#purpose-configuration)

<a id="purpose-encoding"></a>
## Encoding

The encoder adds check bits or bytes to input data. Obtain the output size before writing the result.

| Arguments | Meaning and use |
| --- | --- |
| `conv`, `rs` | Prepared convolutional or Reed–Solomon encoder. |
| `msg`, `msg_len`, `msg_length` | Input message bytes and byte length. |
| `encoded`, `parity` | `encoded` receives the codeword; `parity` receives Reed–Solomon parity bytes. Convolutional `encode_len` returns bits; round up to obtain the byte capacity. |
| `x` | Word for `parity`: the result is 1 for an odd number of set bits, otherwise 0. |

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L276)

  correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded. The length of encoded must be long enough to hold the resulting encoded length, which can be calculated by calling correct_convolutional_encode_len. However, this length should first be converted to bytes, as that function returns the length in bits.

  **Call shape [`correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L276):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encode.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-14)

  Source: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_128e6e0a854da17b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)

- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L310)

  correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

  **Call shape [`correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L310):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-3)

  Source: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_7417b0b7eb49a01f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L341)

  **Call shape [`correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L341):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_dac08bc78825b8dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L369)

  **Call shape [`correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L369):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_35a518dcb32ca340).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L429)

  correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. Shorter blocks will be encoded with virtual padding where the padding is not emitted.

  **Call shape [`correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L429):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=en#line-3)

  Source: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_320400d09ffa620f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L118)

  **Call shape [`encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L118):**

  ```lm2
  code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-45)

  Source: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8dc624226f7b146c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: encode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

- [`code\channel\parity`](../../docs/core_catalog/bindings/code.lm2#L553)

  Misc other

  **LMX example:**

  ```lm2
  code\channel\libcorrect\parity(7)
  ```

  Source-grounded example from the component help. Expected result: 1. Execution: NOT_RUN.

  **Call shape [`parity`](../../docs/core_catalog/bindings/code.lm2#L553):**

  ```lm2
  code\channel\libcorrect\parity(input_x)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65)

  Source: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3a3fdd65c233230c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: parity](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

<a id="example-capi_3a3fdd65c233230c"></a>
### Example: `code\channel\parity`

Compute odd parity of the unsigned bit pattern 7.

```lm2
Examples:
    usage:
        uint: x 7
        return: int
        run:
            return: code\channel\parity(x)
```

With these initialized values, the call in CODE is:

```lm2
C99Help_channel_codes_libcorrect\Examples\usage\run()
```

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L54)

Test execution status: `NOT_RUN`.

The source checks cover these cases:

| Arguments | Result |
| --- | --- |
| `7` | `1` |
| `3` | `0` |

<a id="purpose-decoding"></a>
## Decoding and error correction

The decoder uses the selected code’s redundancy to recover payload data. A soft variant accepts symbol confidence, while erasures identify known losses.

| Arguments | Purpose and use |
| --- | --- |
| `conv`, `rs` | Decoder state with the same parameters used for encoding. |
| `encoded`, `num_encoded_bits`, `encoded_length` | The input code block. Convolutional length is in bits and a multiple of inv_rate; Reed–Solomon encoded_length is bytes. |
| `msg`, `block` | Msg receives decoded bytes. The libcorrect `decode_rs_char` wrapper writes the decoded payload into the supplied `block` buffer. |
| `erasure_locations`, `erasure_length`, `num_erasures` | Known erasure positions and their count assist Reed–Solomon recovery. |

In the soft variant, encoded contains estimates from 0 to 255: 0 represents bit 0, 255 bit 1, and 128 an erasure. `correct_*` decoders return bytes written or −1 on failure. The libcorrect `decode_rs_char` wrapper returns `void` and writes the recovered payload at the start of `block`. Check recovered-message integrity separately.

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L258)

  correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode. This call can cope with some bits being corrupted. This function cannot detect if there are too many bits corrupted, however, and will still write a message even if it is not recovered correctly. It is up to the user to perform checksums or CRC in order to guarantee that the decoded message is intact.

  **Call shape [`correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L258):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-294)

  Source: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_993620d9b9309b06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)

- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L295)

  correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols. This function expects that 1 is mapped to 255 and 0 to 0. An erased symbol should be set to 128. The decoded message may contain errors.

  **Call shape [`correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L295):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-309)

  Source: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0798ab870cb95668).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L326)

  **Call shape [`correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L326):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_62ba1c366a2693ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L357)

  **Call shape [`correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L357):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6c101c1e93ca8fc8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L411)

  correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. This function can recover in spite of some bytes being corrupted.

  **Call shape [`correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L411):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-299)

  Source: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bb61b7190aef74af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L393)

  correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. Additionally, the user can provide the indices of bytes which have been suspected to be corrupted. This erasure information is typically provided by a demodulating or receiving device. This function can recover with some additional errors on top of the erasures.

  **Call shape [`correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L393):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [decode.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-381)

  Source: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_4e1e5b57421ba93e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_decode_with_erasures](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L198)

  **Call shape [`decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L198):**

  ```lm2
  code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-51)

  Source: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5ca74bd1b5fba838).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: decode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

<a id="purpose-configuration"></a>
## Code parameters and workspace

The context retains coding parameters and working arrays between blocks; creation and release belong to the same family.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `vit` | Viterbi state to update, read or release. |
| `encoded_soft`, `n_encoded_groups` | Soft encoded-bit estimates 0…255; `n_encoded_groups` counts groups of 2, 2, 3 or 6 estimates for variants 27, 29, 39, 615. |
| `decoded`, `n_decoded_bits` | Decoded output bytes and requested decoded bit count. |
| `_mystery` | Compatibility parameter of `chainback`; this wrapper ignores it, so pass 0. |

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L214)

  **Call shape [`chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L214):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179)

  Source: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_9c69bf27d8d6e854).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)

- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L222)

  **Call shape [`chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L222):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203)

  Source: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_56e18e9879de279c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)

- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L230)

  **Call shape [`chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L230):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227)

  Source: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_973feced513ef94f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)

- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L238)

  **Call shape [`chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L238):**

  ```lm2
  code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

  Source: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_33f36c148b5822b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)

- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L496)

  **Call shape [`delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L496):**

  ```lm2
  code\channel\libcorrect\delete_viterbi27(input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-166)

  Source: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6f40a0da46ff3025).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L501)

  **Call shape [`delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L501):**

  ```lm2
  code\channel\libcorrect\delete_viterbi29(input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-190)

  Source: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_f0bd3dfb5c9cf168).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L506)

  **Call shape [`delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L506):**

  ```lm2
  code\channel\libcorrect\delete_viterbi39(input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-214)

  Source: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_ed6311cb1c6231d6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L511)

  **Call shape [`delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L511):**

  ```lm2
  code\channel\libcorrect\delete_viterbi615(input_vit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-238)

  Source: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_825b0d1b5f0746b8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L162)

  **Call shape [`update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L162):**

  ```lm2
  code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-173)

  Source: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_06465746ed8393b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi27_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L169)

  **Call shape [`update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L169):**

  ```lm2
  code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-197)

  Source: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_08298eab287c426a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi29_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L176)

  **Call shape [`update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L176):**

  ```lm2
  code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-221)

  Source: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bfc2c1072983a795).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi39_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L183)

  **Call shape [`update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L183):**

  ```lm2
  code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-245)

  Source: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6fa3f67d6947da85).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi615_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Convolutional-code parameters: inverse rate, order, and a polynomial array. Poly contains inv_rate elements; for example, rate 1/2 uses inv_rate = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Reed–Solomon parameters must match between encoder and decoder. The root count sets the parity-byte count; a usual first_consecutive_root/root_gap is 1. |
| `symbol_size`, `pad` | Init_rs_char takes symbol_size = 8; pad shortens the block from 255 to 255 − pad bytes. |
| `num_decoded_bits`, `vit`, `_mystery` | Create_viterbi takes decoded-message capacity in bits. Init_viterbi resets vit; _mystery is an interface-compatibility parameter passed as 0. |

- [`code\channel\create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L66)

  Convolutional Methods

  **Call shape [`create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L66):**

  ```lm2
  code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-162)

  Source: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_054767d4a3f7c150).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)

- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72)

  Rate 1/2, k = 9

  **Call shape [`create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L72):**

  ```lm2
  code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-186)

  Source: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5c6d0b1cc6364c3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78)

  Rate 1/3, k = 9

  **Call shape [`create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L78):**

  ```lm2
  code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-210)

  Source: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_90329349fc535a03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84)

  Rate 1/6, k = 15

  **Call shape [`create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L84):**

  ```lm2
  code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-234)

  Source: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5919f728de22d7df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105)

  Reed-Solomon

  **Call shape [`init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L105):**

  ```lm2
  code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-16)

  Source: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2368c531b6f44f28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L130)

  **Call shape [`init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L130):**

  ```lm2
  code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  Source: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_e62b8c064b548fa2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)

- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L136)

  **Call shape [`init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L136):**

  ```lm2
  code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192)

  Source: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0923d6291774812a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)

- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L142)

  **Call shape [`init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L142):**

  ```lm2
  code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216)

  Source: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8b8212a2a0056eef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)

- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L148)

  **Call shape [`init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L148):**

  ```lm2
  code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240)

  Source: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2ea9799492b5ed67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L446)

  correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

  **Call shape [`correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L446):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [convolutional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-34)

  Source: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_474805c5f9d651f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L461)

  SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

  **Call shape [`correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L461):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3679d2f31b1c9741).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L479)

  correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. The block size must be 255 bytes with 8-bit symbols.

  **Call shape [`correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L479):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [reed-solomon.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-14)

  Source: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_97379cf98839f8c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conv` or `rs` is an object obtained from the corresponding create/init function. Destroy/free releases it; subsequent work uses a new object.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L488)

  **Call shape [`free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L488):**

  ```lm2
  code\channel\libcorrect\free_rs_char(input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fec_shim.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-37)

  Source: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_79473fa948ada8b0).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: free_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L522)

  correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

  **Call shape [`correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L522):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_destroy(input_conv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [convolutional.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-56)

  Source: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b1249244e2976ccc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L531)

  **Call shape [`correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L531):**

  ```lm2
  code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_055b0252dade3088).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L542)

  correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

  **Call shape [`correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L542):**

  ```lm2
  code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [reed-solomon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-37)

  Source: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b72530ca8e8be5f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

[All operator groups](../operators.en.md)
