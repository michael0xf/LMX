# channel_codes:libcorrect — method reference

Pinned source version: `pinned snapshot 2026-02-04; upstream has no release/tag`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_9c69bf27d8d6e854"></a>
## `chainback_viterbi27`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `decoded` | `unsigned char *` | Parameter of the source C declaration. |
| `n_decoded_bits` | `unsigned int` | Parameter of the source C declaration. |
| `_mystery` | `unsigned int` | Parameter of the source C declaration. |

```c
int chainback_viterbi27 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\chainback_viterbi27(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:43](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L43)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_56e18e9879de279c"></a>
## `chainback_viterbi29`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `decoded` | `unsigned char *` | Parameter of the source C declaration. |
| `n_decoded_bits` | `unsigned int` | Parameter of the source C declaration. |
| `_mystery` | `unsigned int` | Parameter of the source C declaration. |

```c
int chainback_viterbi29 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\chainback_viterbi29(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:49](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L49)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_973feced513ef94f"></a>
## `chainback_viterbi39`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `decoded` | `unsigned char *` | Parameter of the source C declaration. |
| `n_decoded_bits` | `unsigned int` | Parameter of the source C declaration. |
| `_mystery` | `unsigned int` | Parameter of the source C declaration. |

```c
int chainback_viterbi39 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\chainback_viterbi39(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:55](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33f36c148b5822b4"></a>
## `chainback_viterbi615`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `decoded` | `unsigned char *` | Parameter of the source C declaration. |
| `n_decoded_bits` | `unsigned int` | Parameter of the source C declaration. |
| `_mystery` | `unsigned int` | Parameter of the source C declaration. |

```c
int chainback_viterbi615 ( void * vit , unsigned char * decoded , unsigned int n_decoded_bits , unsigned int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\chainback_viterbi615(vit := input_vit; decoded := input_decoded; n_decoded_bits := input_n_decoded_bits; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:61](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L61)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_474805c5f9d651f6"></a>
## `correct_convolutional_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `inv_rate` | `size_t` | Parameter of the source C declaration. |
| `order` | `size_t` | Parameter of the source C declaration. |
| `poly` | `const correct_convolutional_polynomial_t *` | Parameter of the source C declaration. |

```c
correct_convolutional * correct_convolutional_create ( size_t inv_rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

correct_convolutional_create allocates and initializes an encoder/decoder for a convolutional code with the given parameters. This function expects that poly will contain inv_rate elements. E.g., to create a conv. code instance with rate 1/2, order 7 and polynomials 0161, 0127, call correct_convolutional_create(2, 7, []correct_convolutional_polynomial_t{0161, 0127});

If this call is successful, it returns a non-NULL pointer.

**Native result:** `correct_convolutional *`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_create(inv_rate := input_inv_rate; order := input_order; poly := input_poly)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:36](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L36) · [correct.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L44)


<a id="method-capi_993620d9b9309b06"></a>
## `correct_convolutional_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional *` | Parameter of the source C declaration. |
| `encoded` | `const uint8_t *` | Parameter of the source C declaration. |
| `num_encoded_bits` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_decode(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [decode.c:292](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/decode.c#L292) · [correct.h:76](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L76) · [correct.h:99](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L99)


<a id="method-capi_0798ab870cb95668"></a>
## `correct_convolutional_decode_soft`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional *` | Parameter of the source C declaration. |
| `encoded` | `const correct_convolutional_soft_t *` | Parameter of the source C declaration. |
| `num_encoded_bits` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_decode_soft(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:102](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L102) · [correct.h:123](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L123)


<a id="method-capi_b1249244e2976ccc"></a>
## `correct_convolutional_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional *` | Parameter of the source C declaration. |

```c
void correct_convolutional_destroy ( correct_convolutional * conv )
```

correct_convolutional_destroy releases all resources associated with conv. This pointer should not be used for further calls after calling destroy.

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_destroy(conv := input_conv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L47) · [correct.h:51](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L51)


<a id="method-capi_128e6e0a854da17b"></a>
## `correct_convolutional_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional *` | Parameter of the source C declaration. |
| `msg` | `const uint8_t *` | Parameter of the source C declaration. |
| `msg_len` | `size_t` | Parameter of the source C declaration. |
| `encoded` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_encode(conv := input_conv; msg := input_msg; msg_len := input_msg_len; encoded := input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [encode.c:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/convolutional/encode.c#L9) · [correct.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L62) · [correct.h:73](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L73)


<a id="method-capi_7417b0b7eb49a01f"></a>
## `correct_convolutional_encode_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional *` | Parameter of the source C declaration. |
| `msg_len` | `size_t` | Parameter of the source C declaration. |

```c
size_t correct_convolutional_encode_len ( correct_convolutional * conv , size_t msg_len )
```

correct_convolutional_encode_len returns the number of *bits* in a msg_len of given size, in *bytes*. In order to convert this returned length to bytes, save the result of the length modulo 8. If it's nonzero, then the length in bytes is length/8 + 1. If it is zero, then the length is just length/8.

**Native result:** `size_t`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_encode_len(conv := input_conv; msg_len := input_msg_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L53) · [correct.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L60)


<a id="method-capi_3679d2f31b1c9741"></a>
## `correct_convolutional_sse_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rate` | `size_t` | Parameter of the source C declaration. |
| `order` | `size_t` | Parameter of the source C declaration. |
| `poly` | `const correct_convolutional_polynomial_t *` | Parameter of the source C declaration. |

```c
correct_convolutional_sse * correct_convolutional_sse_create ( size_t rate , size_t order , const correct_convolutional_polynomial_t * poly )
```

SSE versions of libcorrect's convolutional encoder/decoder. These instances should not be used with the non-sse functions, and non-sse instances should not be used with the sse functions.

**Native result:** `correct_convolutional_sse *`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_create(rate := input_rate; order := input_order; poly := input_poly)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L8) · [correct-sse.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L13)


<a id="method-capi_62ba1c366a2693ac"></a>
## `correct_convolutional_sse_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional_sse *` | Parameter of the source C declaration. |
| `encoded` | `const uint8_t *` | Parameter of the source C declaration. |
| `num_encoded_bits` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

```c
ssize_t correct_convolutional_sse_decode ( correct_convolutional_sse * conv , const uint8_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:23](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L23)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6c101c1e93ca8fc8"></a>
## `correct_convolutional_sse_decode_soft`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional_sse *` | Parameter of the source C declaration. |
| `encoded` | `const correct_convolutional_soft_t *` | Parameter of the source C declaration. |
| `num_encoded_bits` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

```c
ssize_t correct_convolutional_sse_decode_soft ( correct_convolutional_sse * conv , const correct_convolutional_soft_t * encoded , size_t num_encoded_bits , uint8_t * msg )
```

**Native result:** `ssize_t`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_decode_soft(conv := input_conv; encoded := input_encoded; num_encoded_bits := input_num_encoded_bits; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:26](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L26)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_055b0252dade3088"></a>
## `correct_convolutional_sse_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional_sse *` | Parameter of the source C declaration. |

```c
void correct_convolutional_sse_destroy ( correct_convolutional_sse * conv )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_destroy(conv := input_conv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:16](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dac08bc78825b8dd"></a>
## `correct_convolutional_sse_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional_sse *` | Parameter of the source C declaration. |
| `msg` | `const uint8_t *` | Parameter of the source C declaration. |
| `msg_len` | `size_t` | Parameter of the source C declaration. |
| `encoded` | `uint8_t *` | Parameter of the source C declaration. |

```c
size_t correct_convolutional_sse_encode ( correct_convolutional_sse * conv , const uint8_t * msg , size_t msg_len , uint8_t * encoded )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode(conv := input_conv; msg := input_msg; msg_len := input_msg_len; encoded := input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:20](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L20)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35a518dcb32ca340"></a>
## `correct_convolutional_sse_encode_len`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `conv` | `correct_convolutional_sse *` | Parameter of the source C declaration. |
| `msg_len` | `size_t` | Parameter of the source C declaration. |

```c
size_t correct_convolutional_sse_encode_len ( correct_convolutional_sse * conv , size_t msg_len )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_convolutional_sse_encode_len(conv := input_conv; msg_len := input_msg_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct-sse.h:18](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct-sse.h#L18)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97379cf98839f8c8"></a>
## `correct_reed_solomon_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `primitive_polynomial` | `uint16_t` | Parameter of the source C declaration. |
| `first_consecutive_root` | `uint8_t` | Parameter of the source C declaration. |
| `generator_root_gap` | `uint8_t` | Parameter of the source C declaration. |
| `num_roots` | `size_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_reed_solomon_create(primitive_polynomial := input_primitive_polynomial; first_consecutive_root := input_first_consecutive_root; generator_root_gap := input_generator_root_gap; num_roots := input_num_roots)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:183](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L183) · [correct.h:198](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L198)


<a id="method-capi_bb61b7190aef74af"></a>
## `correct_reed_solomon_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `correct_reed_solomon *` | Parameter of the source C declaration. |
| `encoded` | `const uint8_t *` | Parameter of the source C declaration. |
| `encoded_length` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode(rs := input_rs; encoded := input_encoded; encoded_length := input_encoded_length; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:220](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L220) · [correct.h:235](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L235)


<a id="method-capi_4e1e5b57421ba93e"></a>
## `correct_reed_solomon_decode_with_erasures`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `correct_reed_solomon *` | Parameter of the source C declaration. |
| `encoded` | `const uint8_t *` | Parameter of the source C declaration. |
| `encoded_length` | `size_t` | Parameter of the source C declaration. |
| `erasure_locations` | `const uint8_t *` | Parameter of the source C declaration. |
| `erasure_length` | `size_t` | Parameter of the source C declaration. |
| `msg` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_reed_solomon_decode_with_erasures(rs := input_rs; encoded := input_encoded; encoded_length := input_encoded_length; erasure_locations := input_erasure_locations; erasure_length := input_erasure_length; msg := input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:238](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L238) · [correct.h:265](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L265)


<a id="method-capi_b72530ca8e8be5f3"></a>
## `correct_reed_solomon_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `correct_reed_solomon *` | Parameter of the source C declaration. |

```c
void correct_reed_solomon_destroy ( correct_reed_solomon * rs )
```

correct_reed_solomon_destroy releases the resources associated with rs. This pointer should not be used for any functions after this call.

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\correct_reed_solomon_destroy(rs := input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:270](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L270) · [correct.h:274](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L274)


<a id="method-capi_320400d09ffa620f"></a>
## `correct_reed_solomon_encode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `correct_reed_solomon *` | Parameter of the source C declaration. |
| `msg` | `const uint8_t *` | Parameter of the source C declaration. |
| `msg_length` | `size_t` | Parameter of the source C declaration. |
| `encoded` | `uint8_t *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\correct_reed_solomon_encode(rs := input_rs; msg := input_msg; msg_length := input_msg_length; encoded := input_encoded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [correct.h:203](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L203) · [correct.h:217](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/correct.h#L217)


<a id="method-capi_054767d4a3f7c150"></a>
## `create_viterbi27`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Parameter of the source C declaration. |

```c
void * create_viterbi27 ( int num_decoded_bits )
```

Convolutional Methods

Rate 1/2, k = 7

**Native result:** `void *`.

**Call shape:**

```lm2
code\channel\libcorrect\create_viterbi27(num_decoded_bits := input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.c:161](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L161) · [fec_shim.h:39](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L39) · [fec_shim.h:40](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L40)


<a id="method-capi_5c6d0b1cc6364c3d"></a>
## `create_viterbi29`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Parameter of the source C declaration. |

```c
void * create_viterbi29 ( int num_decoded_bits )
```

Rate 1/2, k = 9

**Native result:** `void *`.

**Call shape:**

```lm2
code\channel\libcorrect\create_viterbi29(num_decoded_bits := input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.c:185](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L185) · [fec_shim.h:46](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L46)


<a id="method-capi_90329349fc535a03"></a>
## `create_viterbi39`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Parameter of the source C declaration. |

```c
void * create_viterbi39 ( int num_decoded_bits )
```

Rate 1/3, k = 9

**Native result:** `void *`.

**Call shape:**

```lm2
code\channel\libcorrect\create_viterbi39(num_decoded_bits := input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.c:209](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L209) · [fec_shim.h:52](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L52)


<a id="method-capi_5919f728de22d7df"></a>
## `create_viterbi615`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `num_decoded_bits` | `int` | Parameter of the source C declaration. |

```c
void * create_viterbi615 ( int num_decoded_bits )
```

Rate 1/6, k = 15

**Native result:** `void *`.

**Call shape:**

```lm2
code\channel\libcorrect\create_viterbi615(num_decoded_bits := input_num_decoded_bits)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.c:233](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/src/fec_shim.c#L233) · [fec_shim.h:58](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L58)


<a id="method-capi_5ca74bd1b5fba838"></a>
## `decode_rs_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `void *` | Parameter of the source C declaration. |
| `block` | `unsigned char *` | Parameter of the source C declaration. |
| `erasure_locations` | `int *` | Parameter of the source C declaration. |
| `num_erasures` | `int` | Parameter of the source C declaration. |

```c
void decode_rs_char ( void * rs , unsigned char * block , int * erasure_locations , int num_erasures )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\decode_rs_char(rs := input_rs; block := input_block; erasure_locations := input_erasure_locations; num_erasures := input_num_erasures)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:13](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L13)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f40a0da46ff3025"></a>
## `delete_viterbi27`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |

```c
void delete_viterbi27 ( void * vit )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\delete_viterbi27(vit := input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:44](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L44)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0bd3dfb5c9cf168"></a>
## `delete_viterbi29`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |

```c
void delete_viterbi29 ( void * vit )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\delete_viterbi29(vit := input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:50](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L50)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed6311cb1c6231d6"></a>
## `delete_viterbi39`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |

```c
void delete_viterbi39 ( void * vit )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\delete_viterbi39(vit := input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:56](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_825b0d1b5f0746b8"></a>
## `delete_viterbi615`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |

```c
void delete_viterbi615 ( void * vit )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\delete_viterbi615(vit := input_vit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:62](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L62)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8dc624226f7b146c"></a>
## `encode_rs_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `void *` | Parameter of the source C declaration. |
| `msg` | `const unsigned char *` | Parameter of the source C declaration. |
| `parity` | `unsigned char *` | Parameter of the source C declaration. |

```c
void encode_rs_char ( void * rs , const unsigned char * msg , unsigned char * parity )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\encode_rs_char(rs := input_rs; msg := input_msg; parity := input_parity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:12](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79473fa948ada8b0"></a>
## `free_rs_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rs` | `void *` | Parameter of the source C declaration. |

```c
void free_rs_char ( void * rs )
```

**Native result:** `void`.

**Call shape:**

```lm2
code\channel\libcorrect\free_rs_char(rs := input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:11](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L11)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2368c531b6f44f28"></a>
## `init_rs_char`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `symbol_size` | `int` | Parameter of the source C declaration. |
| `primitive_polynomial` | `int` | Parameter of the source C declaration. |
| `first_consecutive_root` | `int` | Parameter of the source C declaration. |
| `root_gap` | `int` | Parameter of the source C declaration. |
| `number_roots` | `int` | Parameter of the source C declaration. |
| `pad` | `unsigned int` | Parameter of the source C declaration. |

```c
void * init_rs_char ( int symbol_size , int primitive_polynomial , int first_consecutive_root , int root_gap , int number_roots , unsigned int pad )
```

Reed-Solomon

**Native result:** `void *`.

**Call shape:**

```lm2
code\channel\libcorrect\init_rs_char(symbol_size := input_symbol_size; primitive_polynomial := input_primitive_polynomial; first_consecutive_root := input_first_consecutive_root; root_gap := input_root_gap; number_roots := input_number_roots; pad := input_pad)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:8](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L8) · [fec_shim.h:9](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L9)


<a id="method-capi_e62b8c064b548fa2"></a>
## `init_viterbi27`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `_mystery` | `int` | Parameter of the source C declaration. |

```c
int init_viterbi27 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\init_viterbi27(vit := input_vit; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:41](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L41)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0923d6291774812a"></a>
## `init_viterbi29`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `_mystery` | `int` | Parameter of the source C declaration. |

```c
int init_viterbi29 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\init_viterbi29(vit := input_vit; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:47](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L47)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8b8212a2a0056eef"></a>
## `init_viterbi39`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `_mystery` | `int` | Parameter of the source C declaration. |

```c
int init_viterbi39 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\init_viterbi39(vit := input_vit; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:53](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L53)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2ea9799492b5ed67"></a>
## `init_viterbi615`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `_mystery` | `int` | Parameter of the source C declaration. |

```c
int init_viterbi615 ( void * vit , int _mystery )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\init_viterbi615(vit := input_vit; _mystery := input__mystery)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:59](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L59)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a3fdd65c233230c"></a>
## `parity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `unsigned int` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
code\channel\libcorrect\parity(x := input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:64](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L64) · [fec_shim.h:65](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L65)


<a id="method-capi_06465746ed8393b4"></a>
## `update_viterbi27_blk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `encoded_soft` | `unsigned char *` | Parameter of the source C declaration. |
| `n_encoded_groups` | `int` | Parameter of the source C declaration. |

```c
int update_viterbi27_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\update_viterbi27_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:42](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L42)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08298eab287c426a"></a>
## `update_viterbi29_blk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `encoded_soft` | `unsigned char *` | Parameter of the source C declaration. |
| `n_encoded_groups` | `int` | Parameter of the source C declaration. |

```c
int update_viterbi29_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\update_viterbi29_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:48](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L48)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bfc2c1072983a795"></a>
## `update_viterbi39_blk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `encoded_soft` | `unsigned char *` | Parameter of the source C declaration. |
| `n_encoded_groups` | `int` | Parameter of the source C declaration. |

```c
int update_viterbi39_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\update_viterbi39_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:54](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fa3f67d6947da85"></a>
## `update_viterbi615_blk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `vit` | `void *` | Parameter of the source C declaration. |
| `encoded_soft` | `unsigned char *` | Parameter of the source C declaration. |
| `n_encoded_groups` | `int` | Parameter of the source C declaration. |

```c
int update_viterbi615_blk ( void * vit , unsigned char * encoded_soft , int n_encoded_groups )
```

**Native result:** `int`.

**Call shape:**

```lm2
code\channel\libcorrect\update_viterbi615_blk(vit := input_vit; encoded_soft := input_encoded_soft; n_encoded_groups := input_n_encoded_groups)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [fec_shim.h:60](https://github.com/quiet/libcorrect/blob/ee82e6673a806dfdf0a969b975ab36596ecc5401/include/fec_shim.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
