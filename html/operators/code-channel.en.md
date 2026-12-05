# Error-correcting codes

Error-correcting codes — the libcorrect library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `conv`, `rs` | Prepared convolutional or Reed–Solomon encoder. |
| `msg`, `msg_len`, `msg_length` | Input message bytes and byte length. |
| `encoded`, `parity` | `encoded` receives the codeword; `parity` receives Reed–Solomon parity bytes. Convolutional `encode_len` returns bits; round up to obtain the byte capacity. |
| `x` | Word for `parity`: the result is 1 for an odd number of set bits, otherwise 0. |

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L505) — correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded.
- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L520) — correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*.
- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L589)
- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L604)
- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L676) — correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code.
- [`code\channel\encode_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L802)
- [`code\channel\parity`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L379)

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

| Arguments | Purpose and use |
| --- | --- |
| `conv`, `rs` | Decoder state with the same parameters used for encoding. |
| `encoded`, `num_encoded_bits`, `encoded_length` | The input code block. Convolutional length is in bits and a multiple of inv_rate; Reed–Solomon encoded_length is bytes. |
| `msg`, `block` | Msg receives decoded bytes. The libcorrect `decode_rs_char` wrapper writes the decoded payload into the supplied `block` buffer. |
| `erasure_locations`, `erasure_length`, `num_erasures` | Known erasure positions and their count assist Reed–Solomon recovery. |

In the soft variant, encoded contains estimates from 0 to 255: 0 represents bit 0, 255 bit 1, and 128 an erasure. `correct_*` decoders return bytes written or −1 on failure. The libcorrect `decode_rs_char` wrapper returns `void` and writes the recovered payload at the start of `block`. Check recovered-message integrity separately.

- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L463) — correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode.
- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L478) — correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols.
- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L547)
- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L562)
- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L632) — correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes.
- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L647) — correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes.
- [`code\channel\decode_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L739)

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

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L389)
- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L404)
- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L419)
- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L434)
- [`code\channel\delete_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L754)
- [`code\channel\delete_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L766)
- [`code\channel\delete_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L778)
- [`code\channel\delete_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L790)
- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L897)
- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L911)
- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L925)
- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L939)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `inv_rate`, `rate`, `order`, `poly` | Convolutional-code parameters: inverse rate, order, and a polynomial array. Poly contains inv_rate elements; for example, rate 1/2 uses inv_rate = 2. |
| `primitive_polynomial`, `first_consecutive_root`, `generator_root_gap`, `root_gap`, `num_roots`, `number_roots` | Reed–Solomon parameters must match between encoder and decoder. The root count sets the parity-byte count; a usual first_consecutive_root/root_gap is 1. |
| `symbol_size`, `pad` | Init_rs_char takes symbol_size = 8; pad shortens the block from 255 to 255 − pad bytes. |
| `num_decoded_bits`, `vit`, `_mystery` | Create_viterbi takes decoded-message capacity in bits. Init_viterbi resets vit; _mystery is an interface-compatibility parameter passed as 0. |

- [`code\channel\create_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L691)
- [`code\channel\create_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L703)
- [`code\channel\create_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L715)
- [`code\channel\create_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L727)
- [`code\channel\init_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L828)
- [`code\channel\init_viterbi27`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L845)
- [`code\channel\init_viterbi29`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L858)
- [`code\channel\init_viterbi39`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L871)
- [`code\channel\init_viterbi615`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L884)
- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L449) — correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters.
- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L533)
- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L617) — correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conv` or `rs` is an object obtained from the corresponding create/init function. Destroy/free releases it; subsequent work uses a new object.

- [`code\channel\free_rs_char`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L816)
- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L493) — correct_convolutional_destroy releases all resources associated with conv.
- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L577)
- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3#L664) — correct_reed_solomon_destroy releases the resources associated with rs.

[All operator groups](../operators.en.md)
