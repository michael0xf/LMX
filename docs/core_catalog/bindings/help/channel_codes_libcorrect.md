# channel_codes:libcorrect — method reference

Pinned source version: `pinned snapshot 2026-02-04; upstream has no release/tag`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `parity`

The binary representation of 7 is `111`. Check whether the number of set bits is odd.

```lm2
OddBitCount:
    return: int
    run:
        uint: word := 7
        return: code\channel\libcorrect\parity(word)
```

Three set bits give 1. The value 3 has two set bits and gives 0.

[`parity`](#method-capi_3a3fdd65c233230c)

## Practical examples

- [Repair a message with two corrupted bytes](#scenario-more_systems_reed_solomon_repair)

## Function examples

[`correct_convolutional_encode_len`](#worked-capi_7417b0b7eb49a01f) · [`correct_reed_solomon_decode`](#worked-capi_bb61b7190aef74af) · [`correct_reed_solomon_destroy`](#worked-capi_b72530ca8e8be5f3) · [`create_viterbi27`](#worked-capi_054767d4a3f7c150)

[`delete_viterbi27`](#worked-capi_6f40a0da46ff3025)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_9c69bf27d8d6e854"></a>
## `chainback_viterbi27`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `decoded` | `@uchar` | Destination receiving already decoded bytes from the wrapper buffer. † |
| `n_decoded_bits` | `uint` | Requested number of decoded bits to copy from the buffered result. † |
| `_mystery` | `uint` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int chainback_viterbi27 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape [`chainback_viterbi27`](../code.lm2#L223):**

```lm2
code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**C implementation:** [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179)

Source: [fec_shim.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-43) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:43 (libcorrect: chainback_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-43) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211)


<a id="method-capi_56e18e9879de279c"></a>
## `chainback_viterbi29`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `decoded` | `@uchar` | Destination receiving already decoded bytes from the wrapper buffer. † |
| `n_decoded_bits` | `uint` | Requested number of decoded bits to copy from the buffered result. † |
| `_mystery` | `uint` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int chainback_viterbi29 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape [`chainback_viterbi29`](../code.lm2#L232):**

```lm2
code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**C implementation:** [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203)

Source: [fec_shim.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-49) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:49 (libcorrect: chainback_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-49) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211)


<a id="method-capi_973feced513ef94f"></a>
## `chainback_viterbi39`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `decoded` | `@uchar` | Destination receiving already decoded bytes from the wrapper buffer. † |
| `n_decoded_bits` | `uint` | Requested number of decoded bits to copy from the buffered result. † |
| `_mystery` | `uint` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int chainback_viterbi39 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape [`chainback_viterbi39`](../code.lm2#L241):**

```lm2
code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**C implementation:** [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227)

Source: [fec_shim.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-55) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:55 (libcorrect: chainback_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-55) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211)


<a id="method-capi_33f36c148b5822b4"></a>
## `chainback_viterbi615`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `decoded` | `@uchar` | Destination receiving already decoded bytes from the wrapper buffer. † |
| `n_decoded_bits` | `uint` | Requested number of decoded bits to copy from the buffered result. † |
| `_mystery` | `uint` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int chainback_viterbi615 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape [`chainback_viterbi615`](../code.lm2#L250):**

```lm2
code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
```

**C implementation:** [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

Source: [fec_shim.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-61) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:61 (libcorrect: chainback_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-61) · [LMX adapter: code.lm2:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-211)


<a id="method-capi_474805c5f9d651f6"></a>
## `correct_convolutional_create`

correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inv_rate` | `size_t` | Number of encoded output bits per input bit; code rate is its reciprocal. † |
| `order` | `size_t` | Convolutional-code constraint length, determining the encoder memory and trellis size. † |
| `poly` | `const: @correct_convolutional_polynomial_t` | One generator polynomial per encoded bit emitted for each input bit. † |

**LMX result type:** `@correct_convolutional`.

```c
correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

**Native result:** `correct_convolutional *`.

**Call shape [`correct_convolutional_create`](../code.lm2#L476):**

```lm2
code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
```

<details>
<summary>Details from the library documentation</summary>

If this call is successful, it returns a non-NULL pointer.

</details>

**C implementation:** [convolutional.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-34)

Source: [correct.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-36) · [LMX adapter: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-463) · [correct.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-44) · [LMX adapter: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-463)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:44 (libcorrect: correct_convolutional_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-44) · [LMX adapter: code.lm2:463](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-463)


<a id="method-capi_993620d9b9309b06"></a>
## `correct_convolutional_decode`

correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode. This call can cope with some bits being corrupted. This function cannot detect if there are too many bits corrupted, however, and will still write a message even if it is not recovered correctly. It is up to the user to perform checksums or CRC in order to guarantee that the decoded message is intact.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const: @uint8_t` | Packed encoded bits to decode through the Viterbi trellis. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode ( correct_convolutional * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_decode`](../code.lm2#L272):**

```lm2
code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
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

**C implementation:** [decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-294)

Source: [decode.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-292) · [correct.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-76) · [LMX adapter: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-255) · [correct.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-99) · [LMX adapter: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-255)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:99 (libcorrect: correct_convolutional_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-99) · [LMX adapter: code.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-255)


<a id="method-capi_0798ab870cb95668"></a>
## `correct_convolutional_decode_soft`

correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols. This function expects that 1 is mapped to 255 and 0 to 0. An erased symbol should be set to 128. The decoded message may contain errors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const: @correct_convolutional_soft_t` | Soft-decision values: zero represents bit 0, 255 represents bit 1, and 128 an erased/uncertain bit. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode_soft ( correct_convolutional * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_decode_soft`](../code.lm2#L313):**

```lm2
code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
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

**C implementation:** [decode.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-309)

Source: [correct.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-102) · [LMX adapter: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-296) · [correct.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-123) · [LMX adapter: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-296)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:123 (libcorrect: correct_convolutional_decode_soft)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-123) · [LMX adapter: code.lm2:296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-296)


<a id="method-capi_b1249244e2976ccc"></a>
## `correct_convolutional_destroy`

correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |

```c
void correct_convolutional_destroy ( correct_convolutional * conv )
```

**Native result:** `void`.

**Call shape [`correct_convolutional_destroy`](../code.lm2#L555):**

```lm2
code\channel\libcorrect\correct_convolutional_destroy(input_conv)
```

**C implementation:** [convolutional.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-56)

Source: [correct.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-47) · [LMX adapter: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-548) · [correct.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-51) · [LMX adapter: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-548)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:51 (libcorrect: correct_convolutional_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-51) · [LMX adapter: code.lm2:548](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-548)


<a id="method-capi_128e6e0a854da17b"></a>
## `correct_convolutional_encode`

correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded. The length of encoded must be long enough to hold the resulting encoded length, which can be calculated by calling correct_convolutional_encode_len. However, this length should first be converted to bytes, as that function returns the length in bits.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg` | `const: @uint8_t` | Uncoded message bytes to protect with the convolutional code. † |
| `msg_len` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for packed encoded bits, including code-termination output. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_encode ( correct_convolutional * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Native result:** `size_t`.

**Call shape [`correct_convolutional_encode`](../code.lm2#L291):**

```lm2
code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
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

**C implementation:** [encode.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-14)

Source: [encode.c:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-9) · [correct.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-62) · [LMX adapter: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-276) · [correct.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-73) · [LMX adapter: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-276)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:73 (libcorrect: correct_convolutional_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-73) · [LMX adapter: code.lm2:276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-276)


<a id="method-capi_7417b0b7eb49a01f"></a>
## `correct_convolutional_encode_len`

correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg_len` | `size_t` | Input message length in bytes; the returned encoded length is measured in bits. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )
```

**Native result:** `size_t`.

**Call shape [`correct_convolutional_encode_len`](../code.lm2#L329):**

```lm2
code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
```

<a id="worked-capi_7417b0b7eb49a01f"></a>
**LMX example · `correct_convolutional_encode_len`**

Compare the result of `correct_convolutional_encode_len` with a threshold of 16, including the boundary.

```lm2
size_t: measured := code\channel\libcorrect\correct_convolutional_encode_len(conv msg_len)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**C implementation:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-3)

Source: [correct.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-53) · [LMX adapter: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-318) · [correct.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-60) · [LMX adapter: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-318)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:60 (libcorrect: correct_convolutional_encode_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-60) · [LMX adapter: code.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-318)


<a id="method-capi_3679d2f31b1c9741"></a>
## `correct_convolutional_sse_create`

SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rate` | `size_t` | Number of encoded output bits per input bit; code rate is its reciprocal. † |
| `order` | `size_t` | Convolutional-code constraint length, determining the encoder memory and trellis size. † |
| `poly` | `const: @correct_convolutional_polynomial_t` | One generator polynomial per encoded bit emitted for each input bit. † |

**LMX result type:** `@correct_convolutional_sse`.

```c
correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

**Native result:** `correct_convolutional_sse *`.

**Call shape [`correct_convolutional_sse_create`](../code.lm2#L492):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
```

Source: [correct-sse.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-8) · [LMX adapter: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-480) · [correct-sse.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-13) · [LMX adapter: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:13 (libcorrect: correct_convolutional_sse_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-13) · [LMX adapter: code.lm2:480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-480)


<a id="method-capi_62ba1c366a2693ac"></a>
## `correct_convolutional_sse_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const: @uint8_t` | Packed encoded bits to decode through the Viterbi trellis. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_sse_decode`](../code.lm2#L347):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Source: [correct-sse.h:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-23) · [LMX adapter: code.lm2:334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-334)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:23 (libcorrect: correct_convolutional_sse_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-23) · [LMX adapter: code.lm2:334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-334)


<a id="method-capi_6c101c1e93ca8fc8"></a>
## `correct_convolutional_sse_decode_soft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const: @correct_convolutional_soft_t` | Soft-decision values: zero represents bit 0, 255 represents bit 1, and 128 an erased/uncertain bit. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_sse_decode_soft`](../code.lm2#L382):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Source: [correct-sse.h:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-26) · [LMX adapter: code.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-368)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:26 (libcorrect: correct_convolutional_sse_decode_soft)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-26) · [LMX adapter: code.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-368)


<a id="method-capi_055b0252dade3088"></a>
## `correct_convolutional_sse_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |

```c
void correct_convolutional_sse_destroy ( correct_convolutional_sse * conv )
```

**Native result:** `void`.

**Call shape [`correct_convolutional_sse_destroy`](../code.lm2#L565):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
```

Source: [correct-sse.h:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-16) · [LMX adapter: code.lm2:560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-560)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:16 (libcorrect: correct_convolutional_sse_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-16) · [LMX adapter: code.lm2:560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-560)


<a id="method-capi_dac08bc78825b8dd"></a>
## `correct_convolutional_sse_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg` | `const: @uint8_t` | Uncoded message bytes to protect with the convolutional code. † |
| `msg_len` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for packed encoded bits, including code-termination output. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Native result:** `size_t`.

**Call shape [`correct_convolutional_sse_encode`](../code.lm2#L363):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
```

Source: [correct-sse.h:20](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-20) · [LMX adapter: code.lm2:351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-351)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:20 (libcorrect: correct_convolutional_sse_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-20) · [LMX adapter: code.lm2:351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-351)


<a id="method-capi_35a518dcb32ca340"></a>
## `correct_convolutional_sse_encode_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg_len` | `size_t` | Input message length in bytes; the returned encoded length is measured in bits. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_sse_encode_len ( correct_convolutional_sse * conv , size_t msg_len )
```

**Native result:** `size_t`.

**Call shape [`correct_convolutional_sse_encode_len`](../code.lm2#L395):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
```

Source: [correct-sse.h:18](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-18) · [LMX adapter: code.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-387)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct-sse.h:18 (libcorrect: correct_convolutional_sse_encode_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect-sse.h&lang=en#line-18) · [LMX adapter: code.lm2:387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-387)


<a id="method-capi_97379cf98839f8c8"></a>
## `correct_reed_solomon_create`

correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. The block size must be 255 bytes with 8-bit symbols.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `primitive_polynomial` | `uint16_t` | Irreducible primitive polynomial defining the 8-bit-symbol finite field. † |
| `first_consecutive_root` | `uint8_t` | Exponent of the first generator-polynomial root. † |
| `generator_root_gap` | `uint8_t` | Exponent spacing between successive generator-polynomial roots. † |
| `num_roots` | `size_t` | Number of generator roots, equal to the number of parity symbols. † |

**LMX result type:** `@correct_reed_solomon`.

```c
correct_reed_solomon * correct_reed_solomon_create ( uint16_t primitive_polynomial , uint8_t first_consecutive_root , uint8_t generator_root_gap , size_t num_roots )
```

**Native result:** `correct_reed_solomon *`.

**Call shape [`correct_reed_solomon_create`](../code.lm2#L510):**

```lm2
code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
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

**C implementation:** [reed-solomon.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-14)

Source: [correct.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-183) · [LMX adapter: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-497) · [correct.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-198) · [LMX adapter: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-497)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:198 (libcorrect: correct_reed_solomon_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-198) · [LMX adapter: code.lm2:497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-497)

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
        [247]uchar: message
        int: i := 0
        while: i < 247
            message[i] := i
            i += 1
        [255]uchar: encoded
        [247]uchar: restored
        @code\channel\libcorrect\correct_reed_solomon: codec := code\channel\libcorrect\correct_reed_solomon_create(CorrectNative\correct_rs_primitive_polynomial_8_4_3_2_0() 1 1 8)
        Standard\assert(codec != 0)
        Standard\assert(code\channel\libcorrect\correct_reed_solomon_encode(codec @message[0] 247 @encoded[0]) = 255)
        encoded[1] := encoded[1] ^ 0x55
        encoded[249] := encoded[249] ^ 0xa3
        Standard\assert(code\channel\libcorrect\correct_reed_solomon_decode(codec @encoded[0] 255 @restored[0]) = 247)
        Standard\assert(Standard\memcmp(@message[0] @restored[0] 247) = 0)
        code\channel\libcorrect\correct_reed_solomon_destroy(codec)
        Standard\puts("Reed-Solomon: 2 corrupted bytes repaired")
        return: 0
```

Corrupt two bytes of the encoded block. Decoding recovers the original 247 message bytes.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_reed_solomon_repair.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bb61b7190aef74af"></a>
## `correct_reed_solomon_decode`

correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. This function can recover in spite of some bytes being corrupted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `encoded` | `const: @uint8_t` | Received codeword containing payload and parity bytes, possibly with errors. † |
| `encoded_length` | `size_t` | Length or extent of the data referenced by `encoded`. † |
| `msg` | `@uint8_t` | Destination for the corrected payload bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_decode`](../code.lm2#L439):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
```

<a id="worked-capi_bb61b7190aef74af"></a>
**LMX example · `correct_reed_solomon_decode`**

Collect the inputs of `correct_reed_solomon_decode` in one method description.

```lm2
ReadCorrectReedSolomonDecode:
    @code\channel\libcorrect\correct_reed_solomon: rs
    const: @uint8_t: encoded
    size_t: encoded_length
    @uint8_t: msg
    return: native_ssize_t
    run:
        return: code\channel\libcorrect\correct_reed_solomon_decode(rs encoded encoded_length msg)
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

**C implementation:** [decode.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-299)

Source: [correct.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-220) · [LMX adapter: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-425) · [correct.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-235) · [LMX adapter: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-425)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:235 (libcorrect: correct_reed_solomon_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-235) · [LMX adapter: code.lm2:425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-425)


<a id="method-capi_4e1e5b57421ba93e"></a>
## `correct_reed_solomon_decode_with_erasures`

correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. Additionally, the user can provide the indices of bytes which have been suspected to be corrupted. This erasure information is typically provided by a demodulating or receiving device. This function can recover with some additional errors on top of the erasures.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `encoded` | `const: @uint8_t` | Received codeword containing payload and parity bytes, possibly with errors. † |
| `encoded_length` | `size_t` | Length or extent of the data referenced by `encoded`. † |
| `erasure_locations` | `const: @uint8_t` | Known erased symbol positions within the supplied encoded block. † |
| `erasure_length` | `size_t` | Number of known erased symbol positions. † |
| `msg` | `@uint8_t` | Destination for the corrected payload bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode_with_erasures ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , const uint8_t * erasure_locations , size_t erasure_length , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_decode_with_erasures`](../code.lm2#L420):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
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

**C implementation:** [decode.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-381)

Source: [correct.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-238) · [LMX adapter: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-400) · [correct.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-265) · [LMX adapter: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-400)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:265 (libcorrect: correct_reed_solomon_decode_with_erasures)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-265) · [LMX adapter: code.lm2:400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-400)


<a id="method-capi_b72530ca8e8be5f3"></a>
## `correct_reed_solomon_destroy`

correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |

```c
void correct_reed_solomon_destroy ( correct_reed_solomon * rs )
```

**Native result:** `void`.

**Call shape [`correct_reed_solomon_destroy`](../code.lm2#L577):**

```lm2
code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
```

<a id="worked-capi_b72530ca8e8be5f3"></a>
**LMX example · `correct_reed_solomon_destroy`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    code\channel\libcorrect\correct_reed_solomon_destroy(rs)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `correct_reed_solomon_destroy`.

**C implementation:** [reed-solomon.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-37)

Source: [correct.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-270) · [LMX adapter: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-570) · [correct.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-274) · [LMX adapter: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-570)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:274 (libcorrect: correct_reed_solomon_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-274) · [LMX adapter: code.lm2:570](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-570)


<a id="method-capi_320400d09ffa620f"></a>
## `correct_reed_solomon_encode`

correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. Shorter blocks will be encoded with virtual padding where the padding is not emitted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `msg` | `const: @uint8_t` | Payload message bytes to which Reed–Solomon parity is added. † |
| `msg_length` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for payload bytes followed by Reed–Solomon parity. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_encode ( correct_reed_solomon * rs , const uint8_t * msg , size_t msg_length , uint8_t * encoded )
```

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_encode`](../code.lm2#L458):**

```lm2
code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
```

<details>
<summary>Details from the library documentation</summary>

encoded should be at least msg_length + parity length bytes long

It is allowable for msg and encoded to be the same pointer. In
that case, the parity bytes will be written after the msg bytes
end.

This function returns the number of bytes written to encoded.

</details>

**C implementation:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=en#line-3)

Source: [correct.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-203) · [LMX adapter: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-443) · [correct.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-217) · [LMX adapter: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: correct.h:217 (libcorrect: correct_reed_solomon_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Fcorrect.h&lang=en#line-217) · [LMX adapter: code.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-443)


<a id="method-capi_054767d4a3f7c150"></a>
## `create_viterbi27`

Convolutional Methods

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi27 ( int num_decoded_bits )
```

**Native result:** `void *`.

**Call shape [`create_viterbi27`](../code.lm2#L66):**

```lm2
code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
```

<a id="worked-capi_054767d4a3f7c150"></a>
**LMX example · `create_viterbi27`**

Save the address returned by `create_viterbi27` and check it before accessing the data.

```lm2
@: address := code\channel\libcorrect\create_viterbi27(num_decoded_bits)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Rate 1/2, k = 7

</details>

**C implementation:** [fec_shim.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-162)

Source: [fec_shim.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-161) · [fec_shim.h:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-39) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60) · [fec_shim.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-40) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:40 (libcorrect: create_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-40) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)


<a id="method-capi_5c6d0b1cc6364c3d"></a>
## `create_viterbi29`

Rate 1/2, k = 9

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi29 ( int num_decoded_bits )
```

**Native result:** `void *`.

**Call shape [`create_viterbi29`](../code.lm2#L72):**

```lm2
code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
```

**C implementation:** [fec_shim.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-186)

Source: [fec_shim.c:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-185) · [fec_shim.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-46) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:46 (libcorrect: create_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-46) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)


<a id="method-capi_90329349fc535a03"></a>
## `create_viterbi39`

Rate 1/3, k = 9

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi39 ( int num_decoded_bits )
```

**Native result:** `void *`.

**Call shape [`create_viterbi39`](../code.lm2#L78):**

```lm2
code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
```

**C implementation:** [fec_shim.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-210)

Source: [fec_shim.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-209) · [fec_shim.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-52) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:52 (libcorrect: create_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-52) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)


<a id="method-capi_5919f728de22d7df"></a>
## `create_viterbi615`

Rate 1/6, k = 15

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi615 ( int num_decoded_bits )
```

**Native result:** `void *`.

**Call shape [`create_viterbi615`](../code.lm2#L84):**

```lm2
code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
```

**C implementation:** [fec_shim.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-234)

Source: [fec_shim.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-233) · [fec_shim.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-58) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:58 (libcorrect: create_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-58) · [LMX adapter: code.lm2:60](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-60)


<a id="method-capi_5ca74bd1b5fba838"></a>
## `decode_rs_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@` | Compatibility wrapper containing the Reed–Solomon instance, shortened block sizes, padding, and work buffers. † |
| `block` | `@uchar` | Received shortened codeword; corrected payload is written back at the start of this buffer. † |
| `erasure_locations` | `@int` | Erasure positions in the full codeword coordinates; the wrapper subtracts its configured shortening pad. † |
| `num_erasures` | `int` | Number of known erased symbol positions. † |

```c
void decode_rs_char ( void * rs , unsigned char * block , int * erasure_locations , int num_erasures )
```

**Native result:** `void`.

**Call shape [`decode_rs_char`](../code.lm2#L206):**

```lm2
code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
```

**C implementation:** [fec_shim.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-51)

Source: [fec_shim.h:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-13) · [LMX adapter: code.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-193)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:13 (libcorrect: decode_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-13) · [LMX adapter: code.lm2:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-193)


<a id="method-capi_6f40a0da46ff3025"></a>
## `delete_viterbi27`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |

```c
void delete_viterbi27 ( void * vit )
```

**Native result:** `void`.

**Call shape [`delete_viterbi27`](../code.lm2#L528):**

```lm2
code\channel\libcorrect\delete_viterbi27(input_vit)
```

<a id="worked-capi_6f40a0da46ff3025"></a>
**LMX example · `delete_viterbi27`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    code\channel\libcorrect\delete_viterbi27(vit)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `delete_viterbi27`.

**C implementation:** [fec_shim.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-166)

Source: [fec_shim.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-44) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:44 (libcorrect: delete_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-44) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)


<a id="method-capi_f0bd3dfb5c9cf168"></a>
## `delete_viterbi29`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |

```c
void delete_viterbi29 ( void * vit )
```

**Native result:** `void`.

**Call shape [`delete_viterbi29`](../code.lm2#L533):**

```lm2
code\channel\libcorrect\delete_viterbi29(input_vit)
```

**C implementation:** [fec_shim.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-190)

Source: [fec_shim.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-50) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:50 (libcorrect: delete_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-50) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)


<a id="method-capi_ed6311cb1c6231d6"></a>
## `delete_viterbi39`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |

```c
void delete_viterbi39 ( void * vit )
```

**Native result:** `void`.

**Call shape [`delete_viterbi39`](../code.lm2#L538):**

```lm2
code\channel\libcorrect\delete_viterbi39(input_vit)
```

**C implementation:** [fec_shim.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-214)

Source: [fec_shim.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-56) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:56 (libcorrect: delete_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-56) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)


<a id="method-capi_825b0d1b5f0746b8"></a>
## `delete_viterbi615`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |

```c
void delete_viterbi615 ( void * vit )
```

**Native result:** `void`.

**Call shape [`delete_viterbi615`](../code.lm2#L543):**

```lm2
code\channel\libcorrect\delete_viterbi615(input_vit)
```

**C implementation:** [fec_shim.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-238)

Source: [fec_shim.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-62) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:62 (libcorrect: delete_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-62) · [LMX adapter: code.lm2:524](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-524)


<a id="method-capi_8dc624226f7b146c"></a>
## `encode_rs_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@` | Compatibility wrapper containing the Reed–Solomon instance, shortened block sizes, padding, and work buffers. † |
| `msg` | `const: @uchar` | Payload message bytes to which Reed–Solomon parity is added. † |
| `parity` | `@uchar` | Destination for the generated parity symbols only. † |

```c
void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )
```

**Native result:** `void`.

**Call shape [`encode_rs_char`](../code.lm2#L119):**

```lm2
code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
```

**C implementation:** [fec_shim.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-45)

Source: [fec_shim.h:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-12) · [LMX adapter: code.lm2:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:12 (libcorrect: encode_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-12) · [LMX adapter: code.lm2:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-110)


<a id="method-capi_79473fa948ada8b0"></a>
## `free_rs_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@` | Compatibility wrapper containing the Reed–Solomon instance, shortened block sizes, padding, and work buffers. † |

```c
void free_rs_char ( void * rs )
```

**Native result:** `void`.

**Call shape [`free_rs_char`](../code.lm2#L520):**

```lm2
code\channel\libcorrect\free_rs_char(input_rs)
```

**C implementation:** [fec_shim.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-37)

Source: [fec_shim.h:11](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-11) · [LMX adapter: code.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-515)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:11 (libcorrect: free_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-11) · [LMX adapter: code.lm2:515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-515)


<a id="method-capi_2368c531b6f44f28"></a>
## `init_rs_char`

Reed-Solomon

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `symbol_size` | `int` | Bits per Reed–Solomon symbol; the retained implementation accepts only 8. † |
| `primitive_polynomial` | `int` | Irreducible primitive polynomial defining the 8-bit-symbol finite field. † |
| `first_consecutive_root` | `int` | Exponent of the first generator-polynomial root. † |
| `root_gap` | `int` | Exponent spacing between successive generator-polynomial roots. † |
| `number_roots` | `int` | Number of generator roots, equal to the number of parity symbols. † |
| `pad` | `uint` | Number of implicit leading symbols omitted to shorten the 255-symbol codeword. † |

**LMX result type:** `@`.

```c
void * init_rs_char ( int symbol_size , int primitive_polynomial , int first_consecutive_root , int root_gap , int number_roots , unsigned int pad )
```

**Native result:** `void *`.

**Call shape [`init_rs_char`](../code.lm2#L105):**

```lm2
code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
```

**C implementation:** [fec_shim.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-16)

Source: [fec_shim.h:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-8) · [LMX adapter: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-89) · [fec_shim.h:9](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-9) · [LMX adapter: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-89)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:9 (libcorrect: init_rs_char)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-9) · [LMX adapter: code.lm2:89](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-89)


<a id="method-capi_e62b8c064b548fa2"></a>
## `init_viterbi27`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `_mystery` | `int` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int init_viterbi27 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape [`init_viterbi27`](../code.lm2#L131):**

```lm2
code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
```

**C implementation:** [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

Source: [fec_shim.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-41) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:41 (libcorrect: init_viterbi27)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-41) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124)


<a id="method-capi_0923d6291774812a"></a>
## `init_viterbi29`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `_mystery` | `int` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int init_viterbi29 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape [`init_viterbi29`](../code.lm2#L137):**

```lm2
code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
```

**C implementation:** [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192)

Source: [fec_shim.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-47) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:47 (libcorrect: init_viterbi29)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-47) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124)


<a id="method-capi_8b8212a2a0056eef"></a>
## `init_viterbi39`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `_mystery` | `int` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int init_viterbi39 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape [`init_viterbi39`](../code.lm2#L143):**

```lm2
code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
```

**C implementation:** [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216)

Source: [fec_shim.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-53) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:53 (libcorrect: init_viterbi39)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-53) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124)


<a id="method-capi_2ea9799492b5ed67"></a>
## `init_viterbi615`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `_mystery` | `int` | Compatibility argument ignored by this wrapper; it does not select a trellis endpoint state. † |

**LMX result type:** `int`.

```c
int init_viterbi615 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape [`init_viterbi615`](../code.lm2#L149):**

```lm2
code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
```

**C implementation:** [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240)

Source: [fec_shim.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-59) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124) · [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168) · [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192) · [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216) · [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240) · [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179) · [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203) · [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227) · [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:59 (libcorrect: init_viterbi615)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-59) · [LMX adapter: code.lm2:124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-124)


<a id="method-capi_3a3fdd65c233230c"></a>
## `parity`

Misc other

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `uint` | Bit word whose population-count parity is calculated. † |

**LMX result type:** `int`.

```c
static inline int parity ( unsigned int x )
```

**Native result:** `int`.

**LMX example:**

```lm2
code\channel\libcorrect\parity(7)
```

Expected result — `1`.

**Call shape [`parity`](../code.lm2#L588):**

```lm2
code\channel\libcorrect\parity(input_x)
```

**Implementation in header:** [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65) · [LMX adapter: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-582)

Source: [fec_shim.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-64) · [LMX adapter: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-582) · [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65) · [LMX adapter: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-582)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:65 (libcorrect: parity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65) · [LMX adapter: code.lm2:582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-582)


<a id="method-capi_06465746ed8393b4"></a>
## `update_viterbi27_blk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `encoded_soft` | `@uchar` | Soft-decision byte for each received encoded bit. † |
| `n_encoded_groups` | `int` | Number of groups of rate soft bits, including termination groups; the decoder receives this count times the inverse rate. † |

**LMX result type:** `int`.

```c
int update_viterbi27_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape [`update_viterbi27_blk`](../code.lm2#L164):**

```lm2
code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**C implementation:** [fec_shim.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-173)

Source: [fec_shim.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-42) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:42 (libcorrect: update_viterbi27_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-42) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)


<a id="method-capi_08298eab287c426a"></a>
## `update_viterbi29_blk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `encoded_soft` | `@uchar` | Soft-decision byte for each received encoded bit. † |
| `n_encoded_groups` | `int` | Number of groups of rate soft bits, including termination groups; the decoder receives this count times the inverse rate. † |

**LMX result type:** `int`.

```c
int update_viterbi29_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape [`update_viterbi29_blk`](../code.lm2#L172):**

```lm2
code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**C implementation:** [fec_shim.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-197)

Source: [fec_shim.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-48) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:48 (libcorrect: update_viterbi29_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-48) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)


<a id="method-capi_bfc2c1072983a795"></a>
## `update_viterbi39_blk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `encoded_soft` | `@uchar` | Soft-decision byte for each received encoded bit. † |
| `n_encoded_groups` | `int` | Number of groups of rate soft bits, including termination groups; the decoder receives this count times the inverse rate. † |

**LMX result type:** `int`.

```c
int update_viterbi39_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape [`update_viterbi39_blk`](../code.lm2#L180):**

```lm2
code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**C implementation:** [fec_shim.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-221)

Source: [fec_shim.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-54) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:54 (libcorrect: update_viterbi39_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-54) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)


<a id="method-capi_6fa3f67d6947da85"></a>
## `update_viterbi615_blk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vit` | `@` | Viterbi compatibility state with the convolutional decoder and buffered decoded bytes. † |
| `encoded_soft` | `@uchar` | Soft-decision byte for each received encoded bit. † |
| `n_encoded_groups` | `int` | Number of groups of rate soft bits, including termination groups; the decoder receives this count times the inverse rate. † |

**LMX result type:** `int`.

```c
int update_viterbi615_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape [`update_viterbi615_blk`](../code.lm2#L188):**

```lm2
code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

**C implementation:** [fec_shim.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-245)

Source: [fec_shim.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-60) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [C source: fec_shim.h:60 (libcorrect: update_viterbi615_blk)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-60) · [LMX adapter: code.lm2:154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-154)
