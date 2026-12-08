# channel_codes:libcorrect — method reference

Pinned source version: `pinned snapshot 2026-02-04; upstream has no release/tag`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`chainback_viterbi27`](../code.lm2#L214):**

```lm2
code\channel\libcorrect\chainback_viterbi27(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-179)

Source: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)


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

**Call shape [`chainback_viterbi29`](../code.lm2#L222):**

```lm2
code\channel\libcorrect\chainback_viterbi29(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-203)

Source: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)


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

**Call shape [`chainback_viterbi39`](../code.lm2#L230):**

```lm2
code\channel\libcorrect\chainback_viterbi39(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-227)

Source: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)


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

**Call shape [`chainback_viterbi615`](../code.lm2#L238):**

```lm2
code\channel\libcorrect\chainback_viterbi615(input_vit input_decoded input_n_decoded_bits input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-251)

Source: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: chainback_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)


<a id="method-capi_474805c5f9d651f6"></a>
## `correct_convolutional_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `inv_rate` | `size_t` | Number of encoded output bits per input bit; code rate is its reciprocal. † |
| `order` | `size_t` | Convolutional-code constraint length, determining the encoder memory and trellis size. † |
| `poly` | `@const_correct_convolutional_polynomial_t` | One generator polynomial per encoded bit emitted for each input bit. † |

**LMX result type:** `@correct_convolutional`.

```c
correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

If this call is successful, it returns a non-NULL pointer.

**Native result:** `correct_convolutional *`.

**Call shape [`correct_convolutional_create`](../code.lm2#L446):**

```lm2
code\channel\libcorrect\correct_convolutional_create(input_inv_rate input_order input_poly)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [convolutional.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-34)

Source: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)


<a id="method-capi_993620d9b9309b06"></a>
## `correct_convolutional_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const_uint8_t_ptr` | Packed encoded bits to decode through the Viterbi trellis. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode ( correct_convolutional * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

correct_convolutional_decode uses the given conv instance to decode a block encoded by correct_convolutional_encode. This call can cope with some bits being corrupted. This function cannot detect if there are too many bits corrupted, however, and will still write a message even if it is not recovered correctly. It is up to the user to perform checksums or CRC in order to guarantee that the decoded message is intact.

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

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_decode`](../code.lm2#L258):**

```lm2
code\channel\libcorrect\correct_convolutional_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-294)

Source: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76) · [correct.h:99](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)


<a id="method-capi_0798ab870cb95668"></a>
## `correct_convolutional_decode_soft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `@const_correct_convolutional_soft_t` | Soft-decision values: zero represents bit 0, 255 represents bit 1, and 128 an erased/uncertain bit. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_decode_soft ( correct_convolutional * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

correct_convolutional_decode_soft uses the given conv instance to decode a block encoded by correct_convolutional_encode and then modulated/demodulated to 8-bit symbols. This function expects that 1 is mapped to 255 and 0 to 0. An erased symbol should be set to 128. The decoded message may contain errors.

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

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_decode_soft`](../code.lm2#L295):**

```lm2
code\channel\libcorrect\correct_convolutional_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fdecode.c&lang=en#line-309)

Source: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)


<a id="method-capi_b1249244e2976ccc"></a>
## `correct_convolutional_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |

```c
void correct_convolutional_destroy ( correct_convolutional * conv )
```

correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

**Native result:** `void`.

**Call shape [`correct_convolutional_destroy`](../code.lm2#L522):**

```lm2
code\channel\libcorrect\correct_convolutional_destroy(input_conv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [convolutional.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fconvolutional.c&lang=en#line-56)

Source: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)


<a id="method-capi_128e6e0a854da17b"></a>
## `correct_convolutional_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg` | `const_uint8_t_ptr` | Uncoded message bytes to protect with the convolutional code. † |
| `msg_len` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for packed encoded bits, including code-termination output. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_encode ( correct_convolutional * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

correct_convolutional_encode uses the given conv instance to encode a block of data and write it to encoded. The length of encoded must be long enough to hold the resulting encoded length, which can be calculated by calling correct_convolutional_encode_len. However, this length should first be converted to bytes, as that function returns the length in bits.

This function returns the number of bits written to encoded. If
this is not an exact multiple of 8, then it occupies an additional
byte.

shift in most significant bit every time, one byte at a time
shift register takes most recent bit on right, shifts left
poly is written in same order, just & mask message w/ poly

assume that encoded length is long enough?

**Native result:** `size_t`.

**Call shape [`correct_convolutional_encode`](../code.lm2#L276):**

```lm2
code\channel\libcorrect\correct_convolutional_encode(input_conv input_msg input_msg_len input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encode.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-14)

Source: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62) · [correct.h:73](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)


<a id="method-capi_7417b0b7eb49a01f"></a>
## `correct_convolutional_encode_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg_len` | `size_t` | Input message length in bytes; the returned encoded length is measured in bits. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )
```

correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

**Native result:** `size_t`.

**Call shape [`correct_convolutional_encode_len`](../code.lm2#L310):**

```lm2
code\channel\libcorrect\correct_convolutional_encode_len(input_conv input_msg_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Fconvolutional%2Fencode.c&lang=en#line-3)

Source: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)


<a id="method-capi_3679d2f31b1c9741"></a>
## `correct_convolutional_sse_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rate` | `size_t` | Number of encoded output bits per input bit; code rate is its reciprocal. † |
| `order` | `size_t` | Convolutional-code constraint length, determining the encoder memory and trellis size. † |
| `poly` | `@const_correct_convolutional_polynomial_t` | One generator polynomial per encoded bit emitted for each input bit. † |

**LMX result type:** `@correct_convolutional_sse`.

```c
correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

**Native result:** `correct_convolutional_sse *`.

**Call shape [`correct_convolutional_sse_create`](../code.lm2#L461):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_create(input_rate input_order input_poly)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)


<a id="method-capi_62ba1c366a2693ac"></a>
## `correct_convolutional_sse_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `const_uint8_t_ptr` | Packed encoded bits to decode through the Viterbi trellis. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_sse_decode`](../code.lm2#L326):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode(input_conv input_encoded input_num_encoded_bits input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)


<a id="method-capi_6c101c1e93ca8fc8"></a>
## `correct_convolutional_sse_decode_soft`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `encoded` | `@const_correct_convolutional_soft_t` | Soft-decision values: zero represents bit 0, 255 represents bit 1, and 128 an erased/uncertain bit. † |
| `num_encoded_bits` | `size_t` | Number of encoded bits, a multiple of the code's inverse rate; soft input stores one reliability byte per bit. † |
| `msg` | `@uint8_t` | Destination for the recovered message bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape [`correct_convolutional_sse_decode_soft`](../code.lm2#L357):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode_soft(input_conv input_encoded input_num_encoded_bits input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_decode_soft](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)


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

**Call shape [`correct_convolutional_sse_destroy`](../code.lm2#L531):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_destroy(input_conv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)


<a id="method-capi_dac08bc78825b8dd"></a>
## `correct_convolutional_sse_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conv` | `@correct_convolutional_sse` | Convolutional-code instance containing rate/order, generator polynomials, and encoder/Viterbi decoding state. † |
| `msg` | `const_uint8_t_ptr` | Uncoded message bytes to protect with the convolutional code. † |
| `msg_len` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for packed encoded bits, including code-termination output. † |

**LMX result type:** `size_t`.

```c
size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Native result:** `size_t`.

**Call shape [`correct_convolutional_sse_encode`](../code.lm2#L341):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode(input_conv input_msg input_msg_len input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)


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

**Call shape [`correct_convolutional_sse_encode_len`](../code.lm2#L369):**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode_len(input_conv input_msg_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_convolutional_sse_encode_len](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)


<a id="method-capi_97379cf98839f8c8"></a>
## `correct_reed_solomon_create`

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

correct_reed_solomon_create allocates and initializes an encoder/decoder for a given reed solomon error correction code. The block size must be 255 bytes with 8-bit symbols.

This block can repair corrupted bytes. It can handle as
many as num_roots/2 bytes having corruption and still recover
the encoded payload. However, using more num_roots
adds more parity overhead and substantially increases
the computational time for decoding.

primitive_polynomial should be one of the given values in this
file. Sane values for first_consecutive_root and
generator_root_gap are 1 and 1. Not all combinations of
values produce valid codes.

**Native result:** `correct_reed_solomon *`.

**Call shape [`correct_reed_solomon_create`](../code.lm2#L479):**

```lm2
code\channel\libcorrect\correct_reed_solomon_create(input_primitive_polynomial input_first_consecutive_root input_generator_root_gap input_num_roots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [reed-solomon.c:14](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-14)

Source: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_create](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)


<a id="method-capi_bb61b7190aef74af"></a>
## `correct_reed_solomon_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `encoded` | `const_uint8_t_ptr` | Received codeword containing payload and parity bytes, possibly with errors. † |
| `encoded_length` | `size_t` | Length or extent of the data referenced by `encoded`. † |
| `msg` | `@uint8_t` | Destination for the corrected payload bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , uint8_t * msg )
```

correct_reed_solomon_decode uses the rs instance to decode a payload from a block containing payload and parity bytes. This function can recover in spite of some bytes being corrupted.

In most cases, if the block is too corrupted, this function
will return -1 and not perform decoding. It is possible but
unlikely that the payload written to msg will contain
errors when this function returns a positive value.

msg should be long enough to contain a decoded payload for
this encoded block.

This function returns a positive number of bytes written to msg
if it has decoded or -1 if it has encountered an error.

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_decode`](../code.lm2#L411):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode(input_rs input_encoded input_encoded_length input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-299)

Source: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_decode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)


<a id="method-capi_4e1e5b57421ba93e"></a>
## `correct_reed_solomon_decode_with_erasures`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `encoded` | `const_uint8_t_ptr` | Received codeword containing payload and parity bytes, possibly with errors. † |
| `encoded_length` | `size_t` | Length or extent of the data referenced by `encoded`. † |
| `erasure_locations` | `const_uint8_t_ptr` | Known erased symbol positions within the supplied encoded block. † |
| `erasure_length` | `size_t` | Number of known erased symbol positions. † |
| `msg` | `@uint8_t` | Destination for the corrected payload bytes. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_decode_with_erasures ( correct_reed_solomon * rs , const uint8_t * encoded , size_t encoded_length , const uint8_t * erasure_locations , size_t erasure_length , uint8_t * msg )
```

correct_reed_solomon_decode_with_erasures uses the rs instance to decode a payload from a block containing payload and parity bytes. Additionally, the user can provide the indices of bytes which have been suspected to be corrupted. This erasure information is typically provided by a demodulating or receiving device. This function can recover with some additional errors on top of the erasures.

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

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_decode_with_erasures`](../code.lm2#L393):**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(input_rs input_encoded input_encoded_length input_erasure_locations input_erasure_length input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [decode.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fdecode.c&lang=en#line-381)

Source: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_decode_with_erasures](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)


<a id="method-capi_b72530ca8e8be5f3"></a>
## `correct_reed_solomon_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |

```c
void correct_reed_solomon_destroy ( correct_reed_solomon * rs )
```

correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

**Native result:** `void`.

**Call shape [`correct_reed_solomon_destroy`](../code.lm2#L542):**

```lm2
code\channel\libcorrect\correct_reed_solomon_destroy(input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [reed-solomon.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Freed-solomon.c&lang=en#line-37)

Source: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_destroy](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)


<a id="method-capi_320400d09ffa620f"></a>
## `correct_reed_solomon_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@correct_reed_solomon` | Reed–Solomon code instance containing finite-field tables, generator roots, and parity/correction state. † |
| `msg` | `const_uint8_t_ptr` | Payload message bytes to which Reed–Solomon parity is added. † |
| `msg_length` | `size_t` | Length or extent of the data referenced by `msg`. † |
| `encoded` | `@uint8_t` | Destination for payload bytes followed by Reed–Solomon parity. † |

**LMX result type:** `native_ssize_t`.

```c
ssize_t correct_reed_solomon_encode ( correct_reed_solomon * rs , const uint8_t * msg , size_t msg_length , uint8_t * encoded )
```

correct_reed_solomon_encode uses the rs instance to encode parity information onto a block of data. msg_length should be no more than the payload size for one block e.g. no more than 223 for a (255, 223) code. Shorter blocks will be encoded with virtual padding where the padding is not emitted.

encoded should be at least msg_length + parity length bytes long

It is allowable for msg and encoded to be the same pointer. In
that case, the parity bytes will be written after the msg bytes
end.

This function returns the number of bytes written to encoded.

**Native result:** `ssize_t`.

**Call shape [`correct_reed_solomon_encode`](../code.lm2#L429):**

```lm2
code\channel\libcorrect\correct_reed_solomon_encode(input_rs input_msg input_msg_length input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [encode.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Freed-solomon%2Fencode.c&lang=en#line-3)

Source: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: correct_reed_solomon_encode](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)


<a id="method-capi_054767d4a3f7c150"></a>
## `create_viterbi27`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi27 ( int num_decoded_bits )
```

Convolutional Methods

Rate 1/2, k = 7

**Native result:** `void *`.

**Call shape [`create_viterbi27`](../code.lm2#L66):**

```lm2
code\channel\libcorrect\create_viterbi27(input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-162)

Source: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39) · [fec_shim.h:40](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)


<a id="method-capi_5c6d0b1cc6364c3d"></a>
## `create_viterbi29`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi29 ( int num_decoded_bits )
```

Rate 1/2, k = 9

**Native result:** `void *`.

**Call shape [`create_viterbi29`](../code.lm2#L72):**

```lm2
code\channel\libcorrect\create_viterbi29(input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-186)

Source: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)


<a id="method-capi_90329349fc535a03"></a>
## `create_viterbi39`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi39 ( int num_decoded_bits )
```

Rate 1/3, k = 9

**Native result:** `void *`.

**Call shape [`create_viterbi39`](../code.lm2#L78):**

```lm2
code\channel\libcorrect\create_viterbi39(input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-210)

Source: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)


<a id="method-capi_5919f728de22d7df"></a>
## `create_viterbi615`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Expected decoded bit count used to allocate the wrapper's output buffer. † |

**LMX result type:** `@`.

```c
void * create_viterbi615 ( int num_decoded_bits )
```

Rate 1/6, k = 15

**Native result:** `void *`.

**Call shape [`create_viterbi615`](../code.lm2#L84):**

```lm2
code\channel\libcorrect\create_viterbi615(input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-234)

Source: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: create_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)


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

**Call shape [`decode_rs_char`](../code.lm2#L198):**

```lm2
code\channel\libcorrect\decode_rs_char(input_rs input_block input_erasure_locations input_num_erasures)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-51)

Source: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: decode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)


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

**Call shape [`delete_viterbi27`](../code.lm2#L496):**

```lm2
code\channel\libcorrect\delete_viterbi27(input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-166)

Source: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)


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

**Call shape [`delete_viterbi29`](../code.lm2#L501):**

```lm2
code\channel\libcorrect\delete_viterbi29(input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-190)

Source: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)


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

**Call shape [`delete_viterbi39`](../code.lm2#L506):**

```lm2
code\channel\libcorrect\delete_viterbi39(input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-214)

Source: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)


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

**Call shape [`delete_viterbi615`](../code.lm2#L511):**

```lm2
code\channel\libcorrect\delete_viterbi615(input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-238)

Source: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: delete_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)


<a id="method-capi_8dc624226f7b146c"></a>
## `encode_rs_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@` | Compatibility wrapper containing the Reed–Solomon instance, shortened block sizes, padding, and work buffers. † |
| `msg` | `const_uchar_ptr` | Payload message bytes to which Reed–Solomon parity is added. † |
| `parity` | `@uchar` | Destination for the generated parity symbols only. † |

```c
void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )
```

**Native result:** `void`.

**Call shape [`encode_rs_char`](../code.lm2#L118):**

```lm2
code\channel\libcorrect\encode_rs_char(input_rs input_msg input_parity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-45)

Source: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: encode_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)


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

**Call shape [`free_rs_char`](../code.lm2#L488):**

```lm2
code\channel\libcorrect\free_rs_char(input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-37)

Source: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: free_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)


<a id="method-capi_2368c531b6f44f28"></a>
## `init_rs_char`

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

Reed-Solomon

**Native result:** `void *`.

**Call shape [`init_rs_char`](../code.lm2#L105):**

```lm2
code\channel\libcorrect\init_rs_char(input_symbol_size input_primitive_polynomial input_first_consecutive_root input_root_gap input_number_roots input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-16)

Source: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_rs_char](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)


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

**Call shape [`init_viterbi27`](../code.lm2#L130):**

```lm2
code\channel\libcorrect\init_viterbi27(input_vit input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-168)

Source: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi27](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)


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

**Call shape [`init_viterbi29`](../code.lm2#L136):**

```lm2
code\channel\libcorrect\init_viterbi29(input_vit input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-192)

Source: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi29](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)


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

**Call shape [`init_viterbi39`](../code.lm2#L142):**

```lm2
code\channel\libcorrect\init_viterbi39(input_vit input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-216)

Source: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)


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

**Call shape [`init_viterbi615`](../code.lm2#L148):**

```lm2
code\channel\libcorrect\init_viterbi615(input_vit input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-240)

Source: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59) · [fec_shim.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L168) · [fec_shim.c:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L192) · [fec_shim.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L216) · [fec_shim.c:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L240) · [fec_shim.c:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L179) · [fec_shim.c:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L203) · [fec_shim.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L227) · [fec_shim.c:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libcorrect/src/fec_shim.c#L251)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: init_viterbi615](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)


<a id="method-capi_3a3fdd65c233230c"></a>
## `parity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `uint` | Bit word whose population-count parity is calculated. † |

**LMX result type:** `int`.

```c
static inline int parity ( unsigned int x )
```

Misc other

**Native result:** `int`.

**LMX example:**

```lm2
code\channel\libcorrect\parity(7)
```

Source-grounded example from the component help. Expected result: 1. Execution: NOT_RUN.

**Call shape [`parity`](../code.lm2#L553):**

```lm2
code\channel\libcorrect\parity(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [fec_shim.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Finclude%2Ffec_shim.h&lang=en#line-65)

Source: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: parity](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)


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

**Call shape [`update_viterbi27_blk`](../code.lm2#L162):**

```lm2
code\channel\libcorrect\update_viterbi27_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-173)

Source: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi27_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)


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

**Call shape [`update_viterbi29_blk`](../code.lm2#L169):**

```lm2
code\channel\libcorrect\update_viterbi29_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-197)

Source: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi29_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)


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

**Call shape [`update_viterbi39_blk`](../code.lm2#L176):**

```lm2
code\channel\libcorrect\update_viterbi39_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-221)

Source: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi39_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)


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

**Call shape [`update_viterbi615_blk`](../code.lm2#L183):**

```lm2
code\channel\libcorrect\update_viterbi615_blk(input_vit input_encoded_soft input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [fec_shim.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibcorrect%2Fsrc%2Ffec_shim.c&lang=en#line-245)

Source: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Error correction code](https://en.wikipedia.org/wiki/Error_correction_code) · [Repository: libcorrect: update_viterbi615_blk](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)
