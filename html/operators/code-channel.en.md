# Error-correcting codes

Error-correcting codes — the libcorrect library.

[All operator groups](../operators.en.md)

Group: `code\channel`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libcorrect | [Help](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx) | [Adapters](../../docs/core_catalog/bindings/channel_codes_libcorrect.lm3) | [Catalog](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx) |

## Contents

- [Encoding](#purpose-encoding)
- [Decoding and error correction](#purpose-decoding)
- [Code parameters and workspace](#purpose-configuration)

<a id="purpose-encoding"></a>
## Encoding

- [`code\channel\correct_convolutional_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L51) — correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded.
- [`code\channel\correct_convolutional_encode_len`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L52) — correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*.
- [`code\channel\correct_convolutional_sse_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L57)
- [`code\channel\correct_convolutional_sse_encode_len`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L58)
- [`code\channel\correct_reed_solomon_encode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L63) — correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code.
- [`code\channel\encode_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L73)
- [`code\channel\parity`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L80)

<a id="example-capi_3a3fdd65c233230c"></a>
### Example: `code\channel\parity`

Compute odd parity of the unsigned bit pattern 7.

```lmx
Examples:
    usage:
        unsigned: x 7
        return: int
        run:
            return: C99Direct_capi_3a3fdd65c233230c\invoke(x := x)
```

The example check expects: `1`.

[Example and result check](../../docs/core_catalog/bindings/channel_codes_libcorrect.help.lmx)

<a id="purpose-decoding"></a>
## Decoding and error correction

- [`code\channel\correct_convolutional_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L47) — correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters.
- [`code\channel\correct_convolutional_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L48) — correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode.
- [`code\channel\correct_convolutional_decode_soft`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L49) — correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols.
- [`code\channel\correct_convolutional_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L50) — correct_convolutional_destroy releases all resources associated with conv.
- [`code\channel\correct_convolutional_sse_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L53)
- [`code\channel\correct_convolutional_sse_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L54)
- [`code\channel\correct_convolutional_sse_decode_soft`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L55)
- [`code\channel\correct_convolutional_sse_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L56)
- [`code\channel\correct_reed_solomon_create`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L59) — correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code.
- [`code\channel\correct_reed_solomon_decode`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L60) — correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes.
- [`code\channel\correct_reed_solomon_decode_with_erasures`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L61) — correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes.
- [`code\channel\correct_reed_solomon_destroy`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L62) — correct_reed_solomon_destroy releases the resources associated with rs.
- [`code\channel\decode_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L68)

<a id="purpose-configuration"></a>
## Code parameters and workspace

- [`code\channel\chainback_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L43)
- [`code\channel\chainback_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L44)
- [`code\channel\chainback_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L45)
- [`code\channel\chainback_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L46)
- [`code\channel\create_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L64)
- [`code\channel\create_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L65)
- [`code\channel\create_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L66)
- [`code\channel\create_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L67)
- [`code\channel\delete_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L69)
- [`code\channel\delete_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L70)
- [`code\channel\delete_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L71)
- [`code\channel\delete_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L72)
- [`code\channel\free_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L74)
- [`code\channel\init_rs_char`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L75)
- [`code\channel\init_viterbi27`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L76)
- [`code\channel\init_viterbi29`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L77)
- [`code\channel\init_viterbi39`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L78)
- [`code\channel\init_viterbi615`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L79)
- [`code\channel\update_viterbi27_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L81)
- [`code\channel\update_viterbi29_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L82)
- [`code\channel\update_viterbi39_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L83)
- [`code\channel\update_viterbi615_blk`](../../docs/core_catalog/catalog/channel_codes_libcorrect.lmx#L84)

[All operator groups](../operators.en.md)
