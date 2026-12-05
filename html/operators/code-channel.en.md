# Error-correcting codes

Error-correcting codes — the libcorrect library.

[All operator groups](../operators.en.md)

Group: `code\channel`.

Encoding adds redundancy that lets a decoder detect and correct transmission errors. Choose the code parameters and create its working state, then encode or decode blocks; size queries help allocate the output array.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcorrect | [Help](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx) | [Adapters](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3) | Convolutional and Reed-Solomon error-correcting codes plus compatibility helpers. |

## Contents

- [Encoding](#purpose-encoding)
- [Decoding and error correction](#purpose-decoding)
- [Code parameters and workspace](#purpose-configuration)

<a id="purpose-encoding"></a>
## Encoding

The encoder adds check bits or bytes to input data. Obtain the output size before writing the result.

- `code\channel\correct_convolutional_encode` — correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded.
- `code\channel\correct_convolutional_encode_len` — correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*.
- `code\channel\correct_convolutional_sse_encode`
- `code\channel\correct_convolutional_sse_encode_len`
- `code\channel\correct_reed_solomon_encode` — correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code.
- `code\channel\encode_rs_char`
- `code\channel\parity`

<a id="example-capi_3a3fdd65c233230c"></a>
### Example: `code\channel\parity`

Compute odd parity of the unsigned bit pattern 7.

**Checked values**

| Inputs | Result |
| --- | --- |
| `x = 7` | `1` |
| `x = 3` | `0` |

```lmx
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: C99Direct_capi_3a3fdd65c233230c\invoke(x := x)
```

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx#L39) · [LMX test](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx#L53)


<a id="purpose-decoding"></a>
## Decoding and error correction

The decoder uses the selected code’s redundancy to recover payload data. A soft variant accepts symbol confidence, while erasures identify known losses.

- `code\channel\correct_convolutional_decode` — correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode.
- `code\channel\correct_convolutional_decode_soft` — correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols.
- `code\channel\correct_convolutional_sse_decode`
- `code\channel\correct_convolutional_sse_decode_soft`
- `code\channel\correct_reed_solomon_decode` — correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes.
- `code\channel\correct_reed_solomon_decode_with_erasures` — correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes.
- `code\channel\decode_rs_char`

<a id="purpose-configuration"></a>
## Code parameters and workspace

The context retains coding parameters and working arrays between blocks; creation and release belong to the same family.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `code\channel\chainback_viterbi27`
- `code\channel\chainback_viterbi29`
- `code\channel\chainback_viterbi39`
- `code\channel\chainback_viterbi615`
- `code\channel\delete_viterbi27`
- `code\channel\delete_viterbi29`
- `code\channel\delete_viterbi39`
- `code\channel\delete_viterbi615`
- `code\channel\update_viterbi27_blk`
- `code\channel\update_viterbi29_blk`
- `code\channel\update_viterbi39_blk`
- `code\channel\update_viterbi615_blk`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `code\channel\create_viterbi27`
- `code\channel\create_viterbi29`
- `code\channel\create_viterbi39`
- `code\channel\create_viterbi615`
- `code\channel\init_rs_char`
- `code\channel\init_viterbi27`
- `code\channel\init_viterbi29`
- `code\channel\init_viterbi39`
- `code\channel\init_viterbi615`
- `code\channel\correct_convolutional_create` — correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters.
- `code\channel\correct_convolutional_sse_create`
- `code\channel\correct_reed_solomon_create` — correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `code\channel\free_rs_char`
- `code\channel\correct_convolutional_destroy` — correct_convolutional_destroy releases all resources associated with conv.
- `code\channel\correct_convolutional_sse_destroy`
- `code\channel\correct_reed_solomon_destroy` — correct_reed_solomon_destroy releases the resources associated with rs.

[All operator groups](../operators.en.md)
