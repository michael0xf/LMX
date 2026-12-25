# Error-correcting codes

Error-correcting codes — the libcorrect library.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code.channel`.

Encoding adds redundancy that lets a decoder detect and correct transmission errors. Choose the code parameters and create its working state, then encode or decode blocks; size queries help allocate the output array.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcorrect | [Help](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2) · [Example](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#example) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L6) | Convolutional and Reed-Solomon error-correcting codes plus compatibility helpers. |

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

- [`code.channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L236)

  correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded. The length of encoded must be long enough to hold the resulting encoded length, which can be calculated by calling correct_convolutional_encode_len. However, this length should first be converted to bytes, as that function returns the length in bits.

  **Call shape [`correct_convolutional_encode`](../../docs/core_catalog/bindings/code.lm2#L236):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function returns the number of bits written to encoded. If
  this is not an exact multiple of 8, then it occupies an additional
  byte.

  shift in most significant bit every time, one byte at a time
  shift register takes most recent bit on right, shifts left
  poly is written in same order, just & mask message w/ poly

  assume that encoded length is long enough?

  </details>

  **C implementation:** [encode.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-14)

  Source: [encode.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-9) · [correct.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-62) · [LMX adapter: code.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-221)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_128e6e0a854da17b).

  <a id="reading-method-capi_128e6e0a854da17b"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L274)

  correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

  **Call shape [`correct_convolutional_encode_len`](../../docs/core_catalog/bindings/code.lm2#L274):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
  ```

  <a id="worked-capi_7417b0b7eb49a01f"></a>
  **LMX example · `correct_convolutional_encode_len`**

  Compare the result of `correct_convolutional_encode_len` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t code.channel\libcorrect\correct_convolutional_encode_len(conv msg_len)
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-3)

  Source: [correct.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-53) · [LMX adapter: code.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-263) · [correct.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-60) · [LMX adapter: code.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_7417b0b7eb49a01f).

  <a id="reading-method-capi_7417b0b7eb49a01f"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L308)

  **Call shape [`correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/code.lm2#L308):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
  ```

  Source: [correct-sse.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-20) · [LMX adapter: code.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_dac08bc78825b8dd).

  <a id="reading-method-capi_dac08bc78825b8dd"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L340)

  **Call shape [`correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/code.lm2#L340):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
  ```

  Source: [correct-sse.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-18) · [LMX adapter: code.lm2:332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-332)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_35a518dcb32ca340).

  <a id="reading-method-capi_35a518dcb32ca340"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L403)

  correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. Shorter blocks will be encoded with virtual padding where the padding is not emitted.

  **Call shape [`correct_reed_solomon_encode`](../../docs/core_catalog/bindings/code.lm2#L403):**

  ```lm2
  code.channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  encoded should be at least msg_length + parity length bytes long

  It is allowable for msg and encoded to be the same pointer. In
  that case, the parity bytes will be written after the msg bytes
  end.

  This function returns the number of bytes written to encoded.

  </details>

  **C implementation:** [encode.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=en#line-3)

  Source: [correct.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-203) · [LMX adapter: code.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-388) · [correct.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-217) · [LMX adapter: code.lm2:388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-388)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_320400d09ffa620f).

  <a id="reading-method-capi_320400d09ffa620f"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L65)

  **Call shape [`encode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L65):**

  ```lm2
  code.channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
  ```

  **C implementation:** [fec_shim.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-45)

  Source: [fec_shim.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-12) · [LMX adapter: code.lm2:56](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8dc624226f7b146c).

  <a id="reading-method-capi_8dc624226f7b146c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\parity`](../../docs/core_catalog/bindings/code.lm2#L530)

  Misc other

  **LMX example:**

  ```lm2
  code.channel\libcorrect\parity(7)
  ```

  Expected result — `1`.

  **Call shape [`parity`](../../docs/core_catalog/bindings/code.lm2#L530):**

  ```lm2
  code.channel\libcorrect\parity(input_x)
  ```

  **Implementation in header:** [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65) · [LMX adapter: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

  Source: [fec_shim.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-64) · [LMX adapter: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524) · [fec_shim.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65) · [LMX adapter: code.lm2:524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3a3fdd65c233230c).

  <a id="reading-method-capi_3a3fdd65c233230c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

<a id="example-capi_3a3fdd65c233230c"></a>
### LMX example · `parity`

The binary representation of 7 is `111`. Check whether the number of set bits is odd.

```lm2
OddBitCount:
    return: int
    run:
        word :uint 7
        return: code.channel\libcorrect\parity(word)
```

Three set bits give 1. The value 3 has two set bits and gives 0.

[`parity`](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3a3fdd65c233230c) · [Reference inputs](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L42) · [Call check](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lm2#L54)

**Practical examples**

- [Repair a message with two corrupted bytes](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#scenario-more_systems_reed_solomon_repair)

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

- [`code.channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L217)

  correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode. This call can cope with some bits being corrupted. This function cannot detect if there are too many bits corrupted, however, and will still write a message even if it is not recovered correctly. It is up to the user to perform checksums or CRC in order to guarantee that the decoded message is intact.

  **Call shape [`correct_convolutional_decode`](../../docs/core_catalog/bindings/code.lm2#L217):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  num_encoded_bits should contain the length of encoded in *bits*.
  This value need not be an exact multiple of 8. However,
  it must be a multiple of the inv_rate used to create
  the conv instance.

  This function writes the result to msg, which must be large
  enough to hold the decoded message. A good conservative size
  for this buffer is the number of encoded bits multiplied by the
  rate of the code, e.g. for a rate 1/2 code, divide by 2. This
  value should then be converted to bytes to find the correct
  length for msg.

  This function returns the number of bytes written to msg. If
  it fails, it returns -1.

  perform viterbi decoding
  hard decoder

  </details>

  **C implementation:** [decode.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-294)

  Source: [decode.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-292) · [correct.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-76) · [LMX adapter: code.lm2:200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-200)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_993620d9b9309b06).

  <a id="reading-method-capi_993620d9b9309b06"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L258)

  correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols. This function expects that 1 is mapped to 255 and 0 to 0. An erased symbol should be set to 128. The decoded message may contain errors.

  **Call shape [`correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L258):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  num_encoded_bits should contain the length of encoded in *bits*.
  This value need not be an exact multiple of 8. However,
  it must be a multiple of the inv_rate used to create
  the conv instance.

  This function writes the result to msg, which must be large
  enough to hold the decoded message. A good conservative size
  for this buffer is the number of encoded bits multiplied by the
  rate of the code, e.g. for a rate 1/2 code, divide by 2. This
  value should then be converted to bytes to find the correct
  length for msg.

  This function returns the number of bytes written to msg. If
  it fails, it returns -1.

  </details>

  **C implementation:** [decode.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-309)

  Source: [correct.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-102) · [LMX adapter: code.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-241) · [correct.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-123) · [LMX adapter: code.lm2:241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-241)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0798ab870cb95668).

  <a id="reading-method-capi_0798ab870cb95668"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L292)

  **Call shape [`correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/code.lm2#L292):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Source: [correct-sse.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-23) · [LMX adapter: code.lm2:279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-279)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_62ba1c366a2693ac).

  <a id="reading-method-capi_62ba1c366a2693ac"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L327)

  **Call shape [`correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/code.lm2#L327):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
  ```

  Source: [correct-sse.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-26) · [LMX adapter: code.lm2:313](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-313)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6c101c1e93ca8fc8).

  <a id="reading-method-capi_6c101c1e93ca8fc8"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L384)

  correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. This function can recover in spite of some bytes being corrupted.

  **Call shape [`correct_reed_solomon_decode`](../../docs/core_catalog/bindings/code.lm2#L384):**

  ```lm2
  code.channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
  ```

  <a id="worked-capi_bb61b7190aef74af"></a>
  **LMX example · `correct_reed_solomon_decode`**

  Collect the inputs of `correct_reed_solomon_decode` in one method description.

  ```lm2
  ReadCorrectReedSolomonDecode:
      rs :@code.channel\libcorrect\correct_reed_solomon
      const: encoded :@uint8_t
      encoded_length :size_t
      msg :@uint8_t
      return: native_ssize_t
      run:
          return: code.channel\libcorrect\correct_reed_solomon_decode(rs encoded encoded_length msg)
  ```

  Calling `run` yields a `native_ssize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  In most cases, if the block is too corrupted, this function
  will return -1 and not perform decoding. It is possible but
  unlikely that the payload written to msg will contain
  errors when this function returns a positive value.

  msg should be long enough to contain a decoded payload for
  this encoded block.

  This function returns a positive number of bytes written to msg
  if it has decoded or -1 if it has encountered an error.

  </details>

  **C implementation:** [decode.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-299)

  Source: [correct.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-220) · [LMX adapter: code.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-370) · [correct.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-235) · [LMX adapter: code.lm2:370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-370)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bb61b7190aef74af).

  <a id="reading-method-capi_bb61b7190aef74af"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L365)

  correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. Additionally, the user can provide the indices of bytes which have been suspected to be corrupted. This erasure information is typically provided by a demodulating or receiving device. This function can recover with some additional errors on top of the erasures.

  **Call shape [`correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/code.lm2#L365):**

  ```lm2
  code.channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In order to successfully decode, the quantity
  (num_erasures + 2*num_errors) must be less than
  num_roots.

  erasure_locations shold contain erasure_length items.
  erasure_length should not exceed the number of parity
  bytes encoded into this block.

  In most cases, if the block is too corrupted, this function
  will return -1 and not perform decoding. It is possible but
  unlikely that the payload written to msg will contain
  errors when this function returns a positive value.

  msg should be long enough to contain a decoded payload for
  this encoded block.

  This function returns a positive number of bytes written to msg
  if it has decoded or -1 if it has encountered an error.

  </details>

  **C implementation:** [decode.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-381)

  Source: [correct.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-238) · [LMX adapter: code.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-345) · [correct.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-265) · [LMX adapter: code.lm2:345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-345)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_4e1e5b57421ba93e).

  <a id="reading-method-capi_4e1e5b57421ba93e"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L152)

  **Call shape [`decode_rs_char`](../../docs/core_catalog/bindings/code.lm2#L152):**

  ```lm2
  code.channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
  ```

  **C implementation:** [fec_shim.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-51)

  Source: [fec_shim.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-13) · [LMX adapter: code.lm2:139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-139)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5ca74bd1b5fba838).

  <a id="reading-method-capi_5ca74bd1b5fba838"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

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

- [`code.channel\chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L168)

  **Call shape [`chainback_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L168):**

  ```lm2
  code.channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **C implementation:** [fec_shim.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179)

  Source: [fec_shim.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-43) · [LMX adapter: code.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-157) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_9c69bf27d8d6e854).

  <a id="reading-method-capi_9c69bf27d8d6e854"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L177)

  **Call shape [`chainback_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L177):**

  ```lm2
  code.channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **C implementation:** [fec_shim.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203)

  Source: [fec_shim.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-49) · [LMX adapter: code.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-157) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_56e18e9879de279c).

  <a id="reading-method-capi_56e18e9879de279c"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L186)

  **Call shape [`chainback_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L186):**

  ```lm2
  code.channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **C implementation:** [fec_shim.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227)

  Source: [fec_shim.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-55) · [LMX adapter: code.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-157) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_973feced513ef94f).

  <a id="reading-method-capi_973feced513ef94f"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L195)

  **Call shape [`chainback_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L195):**

  ```lm2
  code.channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
  ```

  **C implementation:** [fec_shim.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

  Source: [fec_shim.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-61) · [LMX adapter: code.lm2:157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-157) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_33f36c148b5822b4).

  <a id="reading-method-capi_33f36c148b5822b4"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L470)

  **Call shape [`delete_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L470):**

  ```lm2
  code.channel\libcorrect\delete_viterbi27(input_vit)
  ```

  <a id="worked-capi_6f40a0da46ff3025"></a>
  **LMX example · `delete_viterbi27`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      code.channel\libcorrect\delete_viterbi27(vit)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `delete_viterbi27`.

  **C implementation:** [fec_shim.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-166)

  Source: [fec_shim.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-44) · [LMX adapter: code.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6f40a0da46ff3025).

  <a id="reading-method-capi_6f40a0da46ff3025"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L475)

  **Call shape [`delete_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L475):**

  ```lm2
  code.channel\libcorrect\delete_viterbi29(input_vit)
  ```

  **C implementation:** [fec_shim.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-190)

  Source: [fec_shim.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-50) · [LMX adapter: code.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_f0bd3dfb5c9cf168).

  <a id="reading-method-capi_f0bd3dfb5c9cf168"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L480)

  **Call shape [`delete_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L480):**

  ```lm2
  code.channel\libcorrect\delete_viterbi39(input_vit)
  ```

  **C implementation:** [fec_shim.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-214)

  Source: [fec_shim.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-56) · [LMX adapter: code.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_ed6311cb1c6231d6).

  <a id="reading-method-capi_ed6311cb1c6231d6"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L485)

  **Call shape [`delete_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L485):**

  ```lm2
  code.channel\libcorrect\delete_viterbi615(input_vit)
  ```

  **C implementation:** [fec_shim.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-238)

  Source: [fec_shim.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-62) · [LMX adapter: code.lm2:466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-466)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_825b0d1b5f0746b8).

  <a id="reading-method-capi_825b0d1b5f0746b8"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L110)

  **Call shape [`update_viterbi27_blk`](../../docs/core_catalog/bindings/code.lm2#L110):**

  ```lm2
  code.channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **C implementation:** [fec_shim.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-173)

  Source: [fec_shim.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-42) · [LMX adapter: code.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_06465746ed8393b4).

  <a id="reading-method-capi_06465746ed8393b4"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L118)

  **Call shape [`update_viterbi29_blk`](../../docs/core_catalog/bindings/code.lm2#L118):**

  ```lm2
  code.channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **C implementation:** [fec_shim.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-197)

  Source: [fec_shim.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-48) · [LMX adapter: code.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_08298eab287c426a).

  <a id="reading-method-capi_08298eab287c426a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L126)

  **Call shape [`update_viterbi39_blk`](../../docs/core_catalog/bindings/code.lm2#L126):**

  ```lm2
  code.channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **C implementation:** [fec_shim.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-221)

  Source: [fec_shim.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-54) · [LMX adapter: code.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_bfc2c1072983a795).

  <a id="reading-method-capi_bfc2c1072983a795"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L134)

  **Call shape [`update_viterbi615_blk`](../../docs/core_catalog/bindings/code.lm2#L134):**

  ```lm2
  code.channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
  ```

  **C implementation:** [fec_shim.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-245)

  Source: [fec_shim.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-60) · [LMX adapter: code.lm2:100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-100)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_6fa3f67d6947da85).

  <a id="reading-method-capi_6fa3f67d6947da85"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Convolutional-code parameters: inverse rate, order, and a polynomial array. Poly contains inv_rate elements; for example, rate 1/2 uses inv_rate = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Reed–Solomon parameters must match between encoder and decoder. The root count sets the parity-byte count; a usual first_consecutive_root/root_gap is 1. |
| `symbol_size`, `pad` | Init_rs_char takes symbol_size = 8; pad shortens the block from 255 to 255 − pad bytes. |
| `num_decoded_bits`, `vit`, `_mystery` | Create_viterbi takes decoded-message capacity in bits. Init_viterbi resets vit; _mystery is an interface-compatibility parameter passed as 0. |

- [`code.channel\create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L16)

  Convolutional Methods

  **Call shape [`create_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L16):**

  ```lm2
  code.channel\libcorrect\create_viterbi27(input_num_decoded_bits)
  ```

  <a id="worked-capi_054767d4a3f7c150"></a>
  **LMX example · `create_viterbi27`**

  Save the address returned by `create_viterbi27` and check it before accessing the data.

  ```lm2
  address :@ code.channel\libcorrect\create_viterbi27(num_decoded_bits)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  Rate 1/2, k = 7

  </details>

  **C implementation:** [fec_shim.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-162)

  Source: [fec_shim.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-161) · [fec_shim.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-39) · [LMX adapter: code.lm2:10](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-10)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_054767d4a3f7c150).

  <a id="reading-method-capi_054767d4a3f7c150"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L22)

  Rate 1/2, k = 9

  **Call shape [`create_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L22):**

  ```lm2
  code.channel\libcorrect\create_viterbi29(input_num_decoded_bits)
  ```

  **C implementation:** [fec_shim.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-186)

  Source: [fec_shim.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-185) · [fec_shim.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-46) · [LMX adapter: code.lm2:10](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-10)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5c6d0b1cc6364c3d).

  <a id="reading-method-capi_5c6d0b1cc6364c3d"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L28)

  Rate 1/3, k = 9

  **Call shape [`create_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L28):**

  ```lm2
  code.channel\libcorrect\create_viterbi39(input_num_decoded_bits)
  ```

  **C implementation:** [fec_shim.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-210)

  Source: [fec_shim.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-209) · [fec_shim.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-52) · [LMX adapter: code.lm2:10](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-10)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_90329349fc535a03).

  <a id="reading-method-capi_90329349fc535a03"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L34)

  Rate 1/6, k = 15

  **Call shape [`create_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L34):**

  ```lm2
  code.channel\libcorrect\create_viterbi615(input_num_decoded_bits)
  ```

  **C implementation:** [fec_shim.c:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-234)

  Source: [fec_shim.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-233) · [fec_shim.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-58) · [LMX adapter: code.lm2:10](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-10)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_5919f728de22d7df).

  <a id="reading-method-capi_5919f728de22d7df"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L51)

  Reed-Solomon

  **Call shape [`init_rs_char`](../../docs/core_catalog/bindings/code.lm2#L51):**

  ```lm2
  code.channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
  ```

  **C implementation:** [fec_shim.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-16)

  Source: [fec_shim.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-8) · [LMX adapter: code.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-39) · [fec_shim.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-9) · [LMX adapter: code.lm2:39](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2368c531b6f44f28).

  <a id="reading-method-capi_2368c531b6f44f28"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L77)

  **Call shape [`init_viterbi27`](../../docs/core_catalog/bindings/code.lm2#L77):**

  ```lm2
  code.channel\libcorrect\init_viterbi27(input_vit input__mystery)
  ```

  **C implementation:** [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  Source: [fec_shim.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-41) · [LMX adapter: code.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-70) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_e62b8c064b548fa2).

  <a id="reading-method-capi_e62b8c064b548fa2"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L83)

  **Call shape [`init_viterbi29`](../../docs/core_catalog/bindings/code.lm2#L83):**

  ```lm2
  code.channel\libcorrect\init_viterbi29(input_vit input__mystery)
  ```

  **C implementation:** [fec_shim.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192)

  Source: [fec_shim.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-47) · [LMX adapter: code.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-70) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_0923d6291774812a).

  <a id="reading-method-capi_0923d6291774812a"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L89)

  **Call shape [`init_viterbi39`](../../docs/core_catalog/bindings/code.lm2#L89):**

  ```lm2
  code.channel\libcorrect\init_viterbi39(input_vit input__mystery)
  ```

  **C implementation:** [fec_shim.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216)

  Source: [fec_shim.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-53) · [LMX adapter: code.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-70) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_8b8212a2a0056eef).

  <a id="reading-method-capi_8b8212a2a0056eef"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L95)

  **Call shape [`init_viterbi615`](../../docs/core_catalog/bindings/code.lm2#L95):**

  ```lm2
  code.channel\libcorrect\init_viterbi615(input_vit input__mystery)
  ```

  **C implementation:** [fec_shim.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240)

  Source: [fec_shim.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-59) · [LMX adapter: code.lm2:70](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-70) · [fec_shim.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_2ea9799492b5ed67).

  <a id="reading-method-capi_2ea9799492b5ed67"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L420)

  correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

  **Call shape [`correct_convolutional_create`](../../docs/core_catalog/bindings/code.lm2#L420):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this call is successful, it returns a non-NULL pointer.

  </details>

  **C implementation:** [convolutional.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-34)

  Source: [correct.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-36) · [LMX adapter: code.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-408) · [correct.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-44) · [LMX adapter: code.lm2:408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-408)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_474805c5f9d651f6).

  <a id="reading-method-capi_474805c5f9d651f6"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L435)

  SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

  **Call shape [`correct_convolutional_sse_create`](../../docs/core_catalog/bindings/code.lm2#L435):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
  ```

  Source: [correct-sse.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-8) · [LMX adapter: code.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-424) · [correct-sse.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-13) · [LMX adapter: code.lm2:424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-424)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_3679d2f31b1c9741).

  <a id="reading-method-capi_3679d2f31b1c9741"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L452)

  correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. The block size must be 255 bytes with 8-bit symbols.

  **Call shape [`correct_reed_solomon_create`](../../docs/core_catalog/bindings/code.lm2#L452):**

  ```lm2
  code.channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This block can repair corrupted bytes. It can handle as
  many as num_roots/2 bytes having corruption and still recover
  the encoded payload. However, using more num_roots
  adds more parity overhead and substantially increases
  the computational time for decoding.

  primitive_polynomial should be one of the given values in this
  file. Sane values for first_consecutive_root and
  generator_root_gap are 1 and 1. Not all combinations of
  values produce valid codes.

  </details>

  **C implementation:** [reed-solomon.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-14)

  Source: [correct.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-183) · [LMX adapter: code.lm2:440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-440) · [correct.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-198) · [LMX adapter: code.lm2:440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-440)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_97379cf98839f8c8).

  <a id="reading-method-capi_97379cf98839f8c8"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

  <a id="scenario-more_systems_reed_solomon_repair"></a>
  **Repair a message with two corrupted bytes**

  Add eight Reed–Solomon parity bytes to a 247-byte message. This code can correct up to four unknown byte errors in a block.

  ```lm3
  include: "../bindings/code.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/channel_codes_libcorrect.lm2"

  MoreSystemsReedSolomonRepair:
      return: int
      run:
          message :[247]uchar
          i :int 0
          while: i < 247
              message[i] := i
              i += 1
          encoded :[255]uchar
          restored :[247]uchar
          codec :@code.channel\libcorrect\correct_reed_solomon code.channel\libcorrect\correct_reed_solomon_create(channel_codes_libcorrect.correct_rs_primitive_polynomial_8_4_3_2_0() 1 1 8)
          standard.assert(codec != 0)
          standard.assert(code.channel\libcorrect\correct_reed_solomon_encode(codec @message[0] 247 @encoded[0]) = 255)
          encoded[1] := encoded[1] ^ 0x55
          encoded[249] := encoded[249] ^ 0xa3
          standard.assert(code.channel\libcorrect\correct_reed_solomon_decode(codec @encoded[0] 255 @restored[0]) = 247)
          standard.assert(standard.memcmp(@message[0] @restored[0] 247) = 0)
          code.channel\libcorrect\correct_reed_solomon_destroy(codec)
          standard.puts("Reed-Solomon: 2 corrupted bytes repaired")
          return: 0
  ```

  Corrupt two bytes of the encoded block. Decoding recovers the original 247 message bytes.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.lm3&lang=en&ref=main#line-1)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conv` or `rs` is an object obtained from the corresponding create/init function. Destroy/free releases it; subsequent work uses a new object.

- [`code.channel\free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L462)

  **Call shape [`free_rs_char`](../../docs/core_catalog/bindings/code.lm2#L462):**

  ```lm2
  code.channel\libcorrect\free_rs_char(input_rs)
  ```

  **C implementation:** [fec_shim.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-37)

  Source: [fec_shim.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-11) · [LMX adapter: code.lm2:457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-457)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_79473fa948ada8b0).

  <a id="reading-method-capi_79473fa948ada8b0"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L497)

  correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

  **Call shape [`correct_convolutional_destroy`](../../docs/core_catalog/bindings/code.lm2#L497):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_destroy(input_conv)
  ```

  **C implementation:** [convolutional.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-56)

  Source: [correct.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-47) · [LMX adapter: code.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-490) · [correct.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-51) · [LMX adapter: code.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-490)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b1249244e2976ccc).

  <a id="reading-method-capi_b1249244e2976ccc"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L507)

  **Call shape [`correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/code.lm2#L507):**

  ```lm2
  code.channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
  ```

  Source: [correct-sse.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-16) · [LMX adapter: code.lm2:502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-502)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_055b0252dade3088).

  <a id="reading-method-capi_055b0252dade3088"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

- [`code.channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L519)

  correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

  **Call shape [`correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/code.lm2#L519):**

  ```lm2
  code.channel\libcorrect\correct_reed_solomon_destroy(input_rs)
  ```

  <a id="worked-capi_b72530ca8e8be5f3"></a>
  **LMX example · `correct_reed_solomon_destroy`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      code.channel\libcorrect\correct_reed_solomon_destroy(rs)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `correct_reed_solomon_destroy`.

  **C implementation:** [reed-solomon.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-37)

  Source: [correct.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-270) · [LMX adapter: code.lm2:512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-512) · [correct.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-274) · [LMX adapter: code.lm2:512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-512)

  [Full method reference](../../docs/core_catalog/bindings/help/channel_codes_libcorrect.md#method-capi_b72530ca8e8be5f3).

  <a id="reading-method-capi_b72530ca8e8be5f3"></a>

  [Explore: How messages travel through noisy channels and are recovered](../read.html?doc=html/reading/modems.en.md&lang=en)

[All operator groups](../operators.en.md)
