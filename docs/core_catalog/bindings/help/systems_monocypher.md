# systems:monocypher — method reference

Pinned source version: `4.0.3`. License: BSD-2-Clause OR CC0-1.0.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_65d0083669bd7a23"></a>
## `crypto_aead_init_djb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const_uint8_t_array_8_parameter` | 8-byte nonce selecting this authenticated stream under the key. † |

```c
void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_djb`](../crypto.lm2#L27227):**

```lm2
crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2915)

Source: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)


<a id="method-capi_9d25129663d315e5"></a>
## `crypto_aead_init_ietf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const_uint8_t_array_12_parameter` | 12-byte nonce selecting this authenticated stream under the key. † |

```c
void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_ietf`](../crypto.lm2#L27240):**

```lm2
crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2923)

Source: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)


<a id="method-capi_9651e5e3be7c7a79"></a>
## `crypto_aead_init_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |

```c
void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_x`](../crypto.lm2#L27214):**

```lm2
crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2907)

Source: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)


<a id="method-capi_227491c20a823ef3"></a>
## `crypto_aead_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Destination for the encrypted message bytes. † |
| `mac` | `uint8_t_array_16_parameter` | Destination for the 16-byte message authentication tag. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |
| `ad` | `const_uint8_t_ptr` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `plain_text` | `const_uint8_t_ptr` | Original message bytes to encrypt and authenticate. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

```c
void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Call shape [`crypto_aead_lock`](../crypto.lm2#L27650):**

```lm2
crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2963)

Source: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_lock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)


<a id="method-capi_0316a740b1025af2"></a>
## `crypto_aead_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `plain_text` | `@uint8_t` | Destination for the decrypted message bytes when authentication succeeds. † |
| `mac` | `const_uint8_t_array_16_parameter` | Supplied 16-byte authentication tag to verify against the message. † |
| `ad` | `const_uint8_t_ptr` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `cipher_text` | `const_uint8_t_ptr` | Encrypted message bytes to authenticate and decrypt. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

**LMX result type:** `int`.

```c
int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Call shape [`crypto_aead_read`](../crypto.lm2#L27262):**

```lm2
crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2944)

Source: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_read](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)


<a id="method-capi_7adfb907ea5532f1"></a>
## `crypto_aead_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_text` | `@uint8_t` | Destination for the decrypted message bytes when authentication succeeds. † |
| `mac` | `const_uint8_t_array_16_parameter` | Supplied 16-byte authentication tag to verify against the message. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const_uint8_t_array_24_parameter` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |
| `ad` | `const_uint8_t_ptr` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `cipher_text` | `const_uint8_t_ptr` | Encrypted message bytes to authenticate and decrypt. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

**LMX result type:** `int`.

```c
int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Call shape [`crypto_aead_unlock`](../crypto.lm2#L27452):**

```lm2
crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2974)

Source: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_unlock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)


<a id="method-capi_8a83be9eb1a02676"></a>
## `crypto_aead_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `cipher_text` | `@uint8_t` | Destination for the encrypted message bytes. † |
| `mac` | `uint8_t_array_16_parameter` | Destination for the 16-byte message authentication tag. † |
| `ad` | `const_uint8_t_ptr` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `plain_text` | `const_uint8_t_ptr` | Original message bytes to encrypt and authenticate. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

```c
void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Call shape [`crypto_aead_write`](../crypto.lm2#L27283):**

```lm2
crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2931)

Source: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_write](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)


<a id="method-capi_008a874a61beec3d"></a>
## `crypto_argon2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@uint8_t` | Destination for the password-derived key bytes. † |
| `hash_size` | `uint32_t` | Length or extent of the data referenced by `hash`. † |
| `work_area` | `@` | Caller-provided working memory for Argon2 blocks, sized from the configured memory cost. † |
| `config` | `crypto_argon2_config` | Argon2 variant, memory-block count, pass count and parallelism-lane count. † |
| `inputs` | `crypto_argon2_inputs` | Password and salt byte sequences, each accompanied by its length. † |
| `extras` | `crypto_argon2_extras` | Optional secret key and additional authenticated data, with their byte lengths. † |

```c
void crypto_argon2 ( uint8_t * hash , uint32_t hash_size , void * work_area , crypto_argon2_config config , crypto_argon2_inputs inputs , crypto_argon2_extras extras )
```

**Native result:** `void`.

**Call shape [`crypto_argon2`](../crypto.lm2#L27627):**

```lm2
crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-749)

Source: [monocypher.h:181](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_argon2](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)


<a id="method-capi_5e60129d361b6c2e"></a>
## `crypto_blake2b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@uint8_t` | Destination buffer receiving the BLAKE2b digest of the selected length. † |
| `hash_size` | `size_t` | Length or extent of the data referenced by `hash`. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b`](../crypto.lm2#L27548):**

```lm2
crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-650)

Source: [monocypher.h:126](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)


<a id="method-capi_c2e3c77fe7175bf2"></a>
## `crypto_blake2b_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `hash` | `@uint8_t` | Destination buffer receiving the BLAKE2b digest of the selected length. † |

```c
void crypto_blake2b_final ( crypto_blake2b_ctx * ctx , uint8_t * hash )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_final`](../crypto.lm2#L27307):**

```lm2
crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-628)

Source: [monocypher.h:149](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)


<a id="method-capi_de7d476f373255e6"></a>
## `crypto_blake2b_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `hash_size` | `size_t` | Requested BLAKE2b digest length in bytes. † |

```c
void crypto_blake2b_init ( crypto_blake2b_ctx * ctx , size_t hash_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_init`](../crypto.lm2#L27318):**

```lm2
crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-555)

Source: [monocypher.h:144](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)


<a id="method-capi_8951e2d212bfaa25"></a>
## `crypto_blake2b_keyed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@uint8_t` | Destination buffer receiving the BLAKE2b digest of the selected length. † |
| `hash_size` | `size_t` | Length or extent of the data referenced by `hash`. † |
| `key` | `const_uint8_t_ptr` | Secret key bytes for the keyed BLAKE2b calculation. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_keyed`](../crypto.lm2#L27590):**

```lm2
crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-640)

Source: [monocypher.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b_keyed](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)


<a id="method-capi_e88c50881d8249e9"></a>
## `crypto_blake2b_keyed_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `hash_size` | `size_t` | Requested BLAKE2b digest length in bytes. † |
| `key` | `const_uint8_t_ptr` | Secret key bytes for the keyed BLAKE2b calculation. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |

```c
void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_keyed_init`](../crypto.lm2#L27333):**

```lm2
crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-531)

Source: [monocypher.h:145](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b_keyed_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)


<a id="method-capi_4e926c77875958ce"></a>
## `crypto_blake2b_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_update`](../crypto.lm2#L27296):**

```lm2
crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-560)

Source: [monocypher.h:147](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_blake2b_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)


<a id="method-capi_de3740ee022f0358"></a>
## `crypto_chacha20_djb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const_uint8_t_ptr` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const_uint8_t_array_32_parameter` | Readable 32-byte secret key. |
| `nonce` | `const_uint8_t_array_8_parameter` | Readable 8-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint64_t` | Initial 64-byte block index, represented by uint64_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint64_t`.

```c
uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )
```

ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 8-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

**Call shape [`crypto_chacha20_djb`](../crypto.lm2#L27506):**

```lm2
crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-220)

Source: [monocypher.c:220](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L220) · [monocypher.h:256](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256) · [monocypher.h:254](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L254)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_chacha20_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L256)


<a id="method-capi_3ad2ad99796abd31"></a>
## `crypto_chacha20_h`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `uint8_t_array_32_parameter` | Writable 32-byte destination. |
| `key` | `const_uint8_t_array_32_parameter` | Readable 32-byte key. |
| `in` | `const_uint8_t_array_16_parameter` | Readable 16-byte input used in the initial ChaCha20 state. |

```c
void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )
```

HChaCha20 derives a 32-byte output from a 32-byte key and 16-byte input. The XChaCha20 implementation uses it to obtain its subkey before calling ChaCha20.

**Result:** No C return value; the result is written to out.

This is a specialized construction, not a general-purpose hash. See the [official HChaCha20 usage section](https://monocypher.org/manual/chacha20) for its intended use.

**Call shape [`crypto_chacha20_h`](../crypto.lm2#L27806):**

```lm2
crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-205)

Source: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.c:205](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L205) · [monocypher.h:250](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_chacha20_h](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L250)


<a id="method-capi_bfa8ba0694e99bdb"></a>
## `crypto_chacha20_ietf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const_uint8_t_ptr` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const_uint8_t_array_32_parameter` | Readable 32-byte secret key. |
| `nonce` | `const_uint8_t_array_12_parameter` | Readable 12-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint32_t` | Initial 64-byte block index, represented by uint32_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint32_t`.

```c
uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )
```

ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 12-byte nonce and a 32-bit block counter. A null plain_text requests the raw stream.

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

**Call shape [`crypto_chacha20_ietf`](../crypto.lm2#L27479):**

```lm2
crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-279)

Source: [monocypher.c:279](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L279) · [monocypher.h:262](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_chacha20_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L262)


<a id="method-capi_013c815f79d9dcfb"></a>
## `crypto_chacha20_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const_uint8_t_ptr` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const_uint8_t_array_32_parameter` | Readable 32-byte secret key. |
| `nonce` | `const_uint8_t_array_24_parameter` | Readable 24-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint64_t` | Initial 64-byte block index, represented by uint64_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint64_t`.

```c
uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )
```

XChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 24-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

**Call shape [`crypto_chacha20_x`](../crypto.lm2#L27533):**

```lm2
crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288)

Source: [monocypher.c:288](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.c#L288) · [monocypher.h:268](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_chacha20_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L268)


<a id="method-capi_6149a30314b9161b"></a>
## `crypto_ed25519_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const_uint8_t_array_32_parameter` | Signer's 32-byte public key used to verify the signature. † |
| `message` | `const_uint8_t_ptr` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `int`.

```c
int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Call shape [`crypto_ed25519_check`](../crypto.lm2#L27182):**

```lm2
crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-475)

Source: [monocypher-ed25519.h:124](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_ed25519_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)


<a id="method-capi_4b0dd7136ba9083e"></a>
## `crypto_ed25519_key_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secret_key` | `uint8_t_array_64_parameter` | Destination for the generated 64-byte signing secret-key representation. † |
| `public_key` | `uint8_t_array_32_parameter` | Destination for the generated 32-byte signing public key. † |
| `seed` | `uint8_t_array_32_parameter` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_ed25519_key_pair`](../crypto.lm2#L27911):**

```lm2
crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-417)

Source: [monocypher-ed25519.h:118](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_ed25519_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)


<a id="method-capi_a78da4aa22380e2d"></a>
## `crypto_ed25519_ph_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const_uint8_t_array_32_parameter` | Signer's 32-byte public key used to verify the signature. † |
| `message_hash` | `const_uint8_t_array_64_parameter` | 64-byte precomputed SHA-512 digest of the message for the prehash signature variant. † |

**LMX result type:** `int`.

```c
int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )
```

**Native result:** `int`.

**Call shape [`crypto_ed25519_ph_check`](../crypto.lm2#L27152):**

```lm2
crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-492)

Source: [monocypher-ed25519.h:132](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_ed25519_ph_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)


<a id="method-capi_a587bd3d7d067776"></a>
## `crypto_ed25519_ph_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message_hash` | `const_uint8_t_array_64_parameter` | 64-byte precomputed SHA-512 digest of the message for the prehash signature variant. † |

```c
void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )
```

Pre-hash variants

**Native result:** `void`.

**Call shape [`crypto_ed25519_ph_sign`](../crypto.lm2#L27868):**

```lm2
crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-485)

Source: [monocypher-ed25519.h:128](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L128) · [monocypher-ed25519.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_ed25519_ph_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)


<a id="method-capi_01844052d53afd94"></a>
## `crypto_ed25519_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message` | `const_uint8_t_ptr` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_ed25519_sign`](../crypto.lm2#L27846):**

```lm2
crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-469)

Source: [monocypher-ed25519.h:121](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_ed25519_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)


<a id="method-capi_b2fea0e053aea5d6"></a>
## `crypto_eddsa_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const_uint8_t_array_32_parameter` | Signer's 32-byte public key used to verify the signature. † |
| `message` | `const_uint8_t_ptr` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `int`.

```c
int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Call shape [`crypto_eddsa_check`](../crypto.lm2#L27190):**

```lm2
crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2363)

Source: [monocypher.h:225](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_check](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)


<a id="method-capi_dae24583143a317a"></a>
## `crypto_eddsa_check_equation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const_uint8_t_array_64_parameter` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const_uint8_t_array_32_parameter` | Signer's 32-byte public key used to verify the signature. † |
| `h_ram` | `const_uint8_t_array_32_parameter` | Reduced 32-byte challenge scalar derived from the signature commitment, public key and message. † |

**LMX result type:** `int`.

```c
int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )
```

**Native result:** `int`.

**Call shape [`crypto_eddsa_check_equation`](../crypto.lm2#L27166):**

```lm2
crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2000)

Source: [monocypher.h:240](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_check_equation](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)


<a id="method-capi_8b14b575f514e503"></a>
## `crypto_eddsa_key_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secret_key` | `uint8_t_array_64_parameter` | Destination for the generated 64-byte signing secret-key representation. † |
| `public_key` | `uint8_t_array_32_parameter` | Destination for the generated 32-byte signing public key. † |
| `seed` | `uint8_t_array_32_parameter` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_key_pair`](../crypto.lm2#L27918):**

```lm2
crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2248)

Source: [monocypher.h:219](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)


<a id="method-capi_00f4586875e3d90b"></a>
## `crypto_eddsa_mul_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `uint8_t_array_32_parameter` | Destination for the scalar (a × b + c) reduced modulo the group order. † |
| `a` | `const_uint8_t_array_32_parameter` | One of the two input scalar factors in (a × b + c). † |
| `b` | `const_uint8_t_array_32_parameter` | One of the two input scalar factors in (a × b + c). † |
| `c` | `const_uint8_t_array_32_parameter` | Input scalar added to the product a × b before reduction. † |

```c
void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_mul_add`](../crypto.lm2#L27790):**

```lm2
crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1699)

Source: [monocypher.h:235](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_mul_add](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)


<a id="method-capi_4be0922f97fad5d2"></a>
## `crypto_eddsa_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reduced` | `uint8_t_array_32_parameter` | Destination for the 32-byte little-endian scalar reduced modulo the group order. † |
| `expanded` | `const_uint8_t_array_64_parameter` | Input 64-byte little-endian integer to reduce modulo the group order. † |

```c
void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_reduce`](../crypto.lm2#L27831):**

```lm2
crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:1690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1690)

Source: [monocypher.h:234](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_reduce](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)


<a id="method-capi_b08c4fc83c8e243d"></a>
## `crypto_eddsa_scalarbase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `uint8_t_array_32_parameter` | Destination for the encoded curve point obtained by multiplying the base point by scalar. † |
| `scalar` | `const_uint8_t_array_32_parameter` | 32-byte scalar multiplier of the curve's base point. † |

```c
void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_scalarbase`](../crypto.lm2#L27726):**

```lm2
crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2240)

Source: [monocypher.h:239](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_scalarbase](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)


<a id="method-capi_b38ee4947a17e7c4"></a>
## `crypto_eddsa_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `uint8_t_array_64_parameter` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const_uint8_t_array_64_parameter` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message` | `const_uint8_t_ptr` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_sign`](../crypto.lm2#L27854):**

```lm2
crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2335)

Source: [monocypher.h:222](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_sign](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)


<a id="method-capi_1a96c4d4019746d8"></a>
## `crypto_eddsa_to_x25519`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x25519` | `uint8_t_array_32_parameter` | Destination for the public key converted to the X25519 curve representation. † |
| `eddsa` | `const_uint8_t_array_32_parameter` | Encoded EdDSA public key to convert to X25519. † |

```c
void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )
```

Conversion to X25519

**Native result:** `void`.

**Call shape [`crypto_eddsa_to_x25519`](../crypto.lm2#L27748):**

```lm2
crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2374)

Source: [monocypher.h:229](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L229) · [monocypher.h:230](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_to_x25519](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)


<a id="method-capi_afb124e58d90502c"></a>
## `crypto_eddsa_trim_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `uint8_t_array_32_parameter` | Destination for the scalar after applying the EdDSA bit-clamping rules. † |
| `in` | `const_uint8_t_array_32_parameter` | Input scalar bytes to which the EdDSA bit-clamping rules are applied. † |

```c
void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )
```

EdDSA building blocks

**Native result:** `void`.

**Call shape [`crypto_eddsa_trim_scalar`](../crypto.lm2#L27699):**

```lm2
crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1501)

Source: [monocypher.h:232](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L232) · [monocypher.h:233](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_eddsa_trim_scalar](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)


<a id="method-capi_cce8dc061933a130"></a>
## `crypto_elligator_key_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hidden` | `uint8_t_array_32_parameter` | Destination for the 32-byte Elligator representative of the public curve point. † |
| `secret_key` | `uint8_t_array_32_parameter` | Destination for the 32-byte secret scalar paired with the hidden public-key representative. † |
| `seed` | `uint8_t_array_32_parameter` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )
```

Easy to use key pair generation

**Native result:** `void`.

**Call shape [`crypto_elligator_key_pair`](../crypto.lm2#L27942):**

```lm2
crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2746)

Source: [monocypher.h:313](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L313) · [monocypher.h:314](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)


<a id="method-capi_df3d146475a350d5"></a>
## `crypto_elligator_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curve` | `uint8_t_array_32_parameter` | Destination for the encoded curve point mapped from the hidden representative. † |
| `hidden` | `const_uint8_t_array_32_parameter` | 32-byte Elligator representative to map to a curve point. † |

```c
void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_elligator_map`](../crypto.lm2#L27677):**

```lm2
crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2655)

Source: [monocypher.h:309](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_map](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)


<a id="method-capi_96bd24b8a048b54f"></a>
## `crypto_elligator_rev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hidden` | `uint8_t_array_32_parameter` | Destination for the 32-byte Elligator representative of the public curve point. † |
| `curve` | `const_uint8_t_array_32_parameter` | Encoded curve point for which an Elligator representative is sought. † |
| `tweak` | `uint8_t` | Bit choices selecting an inverse representative and the two padding bits of its encoding. † |

**LMX result type:** `int`.

```c
int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )
```

**Native result:** `int`.

**Call shape [`crypto_elligator_rev`](../crypto.lm2#L27820):**

```lm2
crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2715)

Source: [monocypher.h:310](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_rev](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)


<a id="method-capi_e42d998e7a39d1a6"></a>
## `crypto_poly1305`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mac` | `uint8_t_array_16_parameter` | Destination for the 16-byte Poly1305 message authentication tag. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte one-time authentication key for Poly1305. † |

```c
void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )
```

Poly 1305 ---------

This is a *one time* authenticator.
Disclosing the mac reveals the key.
See crypto_lock() on how to use it properly.

Direct interface

**Native result:** `void`.

**Call shape [`crypto_poly1305`](../crypto.lm2#L27666):**

```lm2
crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-443)

Source: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)


<a id="method-capi_3d051ae3f26dc6ff"></a>
## `crypto_poly1305_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `mac` | `uint8_t_array_16_parameter` | Destination for the 16-byte Poly1305 message authentication tag. † |

```c
void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_final`](../crypto.lm2#L27368):**

```lm2
crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-414)

Source: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)


<a id="method-capi_b62de33bdd3f09f5"></a>
## `crypto_poly1305_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `key` | `const_uint8_t_array_32_parameter` | 32-byte one-time authentication key for Poly1305. † |

```c
void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_init`](../crypto.lm2#L27344):**

```lm2
crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-367)

Source: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)


<a id="method-capi_1d5b01688ef6eb2c"></a>
## `crypto_poly1305_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_update`](../crypto.lm2#L27357):**

```lm2
crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-378)

Source: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)


<a id="method-capi_e861f9254ba496e9"></a>
## `crypto_sha512`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `uint8_t_array_64_parameter` | Destination for the 64-byte SHA-512 digest. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512`](../crypto.lm2#L27881):**

```lm2
crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-304)

Source: [monocypher-ed25519.h:90](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)


<a id="method-capi_a027cc20a641bf6a"></a>
## `crypto_sha512_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |
| `hash` | `uint8_t_array_64_parameter` | Destination for the 64-byte SHA-512 digest. † |

```c
void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_final`](../crypto.lm2#L27392):**

```lm2
crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-275)

Source: [monocypher-ed25519.h:89](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)


<a id="method-capi_878bb623edff5862"></a>
## `crypto_sha512_hkdf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `okm` | `@uint8_t` | Destination for the derived output key material. † |
| `okm_size` | `size_t` | Length or extent of the data referenced by `okm`. † |
| `ikm` | `const_uint8_t_ptr` | Input key material from which HKDF extracts a pseudorandom key. † |
| `ikm_size` | `size_t` | Length or extent of the data referenced by `ikm`. † |
| `salt` | `const_uint8_t_ptr` | Salt bytes used during the HKDF extraction stage. † |
| `salt_size` | `size_t` | Length or extent of the data referenced by `salt`. † |
| `info` | `const_uint8_t_ptr` | Application-specific context bytes that distinguish the derived key's purpose. † |
| `info_size` | `size_t` | Length or extent of the data referenced by `info`. † |

```c
void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hkdf`](../crypto.lm2#L27571):**

```lm2
crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-399)

Source: [monocypher-ed25519.h:109](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: monocypher: crypto_sha512_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)


<a id="method-capi_69de428f899daf0e"></a>
## `crypto_sha512_hkdf_expand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `okm` | `@uint8_t` | Destination for the derived output key material. † |
| `okm_size` | `size_t` | Length or extent of the data referenced by `okm`. † |
| `prk` | `const_uint8_t_ptr` | Pseudorandom key produced by the HKDF extraction stage. † |
| `prk_size` | `size_t` | Length or extent of the data referenced by `prk`. † |
| `info` | `const_uint8_t_ptr` | Application-specific context bytes that distinguish the derived key's purpose. † |
| `info_size` | `size_t` | Length or extent of the data referenced by `info`. † |

```c
void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hkdf_expand`](../crypto.lm2#L27608):**

```lm2
crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-366)

Source: [monocypher-ed25519.h:106](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: monocypher: crypto_sha512_hkdf_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)


<a id="method-capi_cf86fd4fb260b8f1"></a>
## `crypto_sha512_hmac`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hmac` | `uint8_t_array_64_parameter` | Destination for the 64-byte HMAC-SHA-512 authentication code. † |
| `key` | `const_uint8_t_ptr` | Secret key bytes used by HMAC-SHA-512. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac`](../crypto.lm2#L27898):**

```lm2
crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-354)

Source: [monocypher-ed25519.h:100](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_hmac](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)


<a id="method-capi_05e5221c2744eeae"></a>
## `crypto_sha512_hmac_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `hmac` | `uint8_t_array_64_parameter` | Destination for the 64-byte HMAC-SHA-512 authentication code. † |

```c
void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_final`](../crypto.lm2#L27428):**

```lm2
crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-338)

Source: [monocypher-ed25519.h:99](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_hmac_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)


<a id="method-capi_0feee801d7e96315"></a>
## `crypto_sha512_hmac_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `key` | `const_uint8_t_ptr` | Secret key bytes used by HMAC-SHA-512. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |

```c
void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_init`](../crypto.lm2#L27405):**

```lm2
crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-315)

Source: [monocypher-ed25519.h:95](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_hmac_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)


<a id="method-capi_9d7fec1b59857b41"></a>
## `crypto_sha512_hmac_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_update`](../crypto.lm2#L27417):**

```lm2
crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-332)

Source: [monocypher-ed25519.h:97](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_hmac_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)


<a id="method-capi_485f062d722ec821"></a>
## `crypto_sha512_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |

```c
void crypto_sha512_init ( crypto_sha512_ctx * ctx )
```

SHA 512 -------

**Native result:** `void`.

**Call shape [`crypto_sha512_init`](../crypto.lm2#L27928):**

```lm2
crypto\monocypher\crypto_sha512_init(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-196)

Source: [monocypher-ed25519.h:84](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L84) · [monocypher-ed25519.h:86](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)


<a id="method-capi_6533ea3b35cd76ef"></a>
## `crypto_sha512_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |
| `message` | `const_uint8_t_ptr` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_update`](../crypto.lm2#L27381):**

```lm2
crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher-ed25519.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-212)

Source: [monocypher-ed25519.h:87](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_sha512_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)


<a id="method-capi_4413cc7f1b85b981"></a>
## `crypto_verify16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_uint8_t_array_16_parameter` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const_uint8_t_array_16_parameter` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify16`](../crypto.lm2#L27034):**

```lm2
crypto\monocypher\crypto_verify16(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-160)

Source: [monocypher.h:70](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify16](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)


<a id="method-capi_b5bd910ce5815e10"></a>
## `crypto_verify32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_uint8_t_array_32_parameter` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const_uint8_t_array_32_parameter` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify32`](../crypto.lm2#L27046):**

```lm2
crypto\monocypher\crypto_verify32(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-161)

Source: [monocypher.h:71](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify32](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)


<a id="method-capi_ef1a6a609a38235d"></a>
## `crypto_verify64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_uint8_t_array_64_parameter` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const_uint8_t_array_64_parameter` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify64`](../crypto.lm2#L27058):**

```lm2
crypto\monocypher\crypto_verify64(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-162)

Source: [monocypher.h:72](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify64](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)


<a id="method-capi_77bf5443b313f4b8"></a>
## `crypto_wipe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secret` | `@` | Memory containing sensitive bytes to overwrite. † |
| `size` | `size_t` | Number of bytes to overwrite in the secret memory region. † |

```c
void crypto_wipe ( void * secret , size_t size )
```

**Native result:** `void`.

**Call shape [`crypto_wipe`](../crypto.lm2#L27201):**

```lm2
crypto\monocypher\crypto_wipe(input_secret input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-164)

Source: [monocypher.h:77](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_wipe](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)


<a id="method-capi_fcbcd438516c5b1d"></a>
## `crypto_x25519`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `raw_shared_secret` | `uint8_t_array_32_parameter` | Destination for the raw 32-byte shared curve value before key derivation. † |
| `your_secret_key` | `const_uint8_t_array_32_parameter` | Local participant's 32-byte secret scalar. † |
| `their_public_key` | `const_uint8_t_array_32_parameter` | Remote participant's 32-byte encoded public curve point. † |

```c
void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519`](../crypto.lm2#L27775):**

```lm2
crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1578)

Source: [monocypher.h:194](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L194)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L194)


<a id="method-capi_1016e58fc612ff24"></a>
## `crypto_x25519_dirty_fast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pk` | `uint8_t_array_32_parameter` | Destination for the public curve point suitable for Elligator reverse mapping. † |
| `sk` | `const_uint8_t_array_32_parameter` | Secret scalar used by the Elligator-compatible public-key calculation. † |

```c
void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_dirty_fast`](../crypto.lm2#L27709):**

```lm2
crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2558)

Source: [monocypher.h:212](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519_dirty_fast](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L212)


<a id="method-capi_bff702dac6edc445"></a>
## `crypto_x25519_dirty_small`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pk` | `uint8_t_array_32_parameter` | Destination for the public curve point suitable for Elligator reverse mapping. † |
| `sk` | `const_uint8_t_array_32_parameter` | Secret scalar used by the Elligator-compatible public-key calculation. † |

```c
void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

"Dirty" versions of x25519_public_key(). Use with crypto_elligator_rev(). Leaks 3 bits of the private key.

**Native result:** `void`.

**Call shape [`crypto_x25519_dirty_small`](../crypto.lm2#L27716):**

```lm2
crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2477)

Source: [monocypher.h:208](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L208) · [monocypher.h:211](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L211)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519_dirty_small](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L211)


<a id="method-capi_9b94762901977381"></a>
## `crypto_x25519_inverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blind_salt` | `uint8_t_array_32_parameter` | Destination for the curve point after scalar division by the private key. † |
| `private_key` | `const_uint8_t_array_32_parameter` | Secret scalar whose multiplicative inverse is applied to the curve point. † |
| `curve_point` | `const_uint8_t_array_32_parameter` | Encoded curve point to divide by the private scalar. † |

```c
void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )
```

scalar "division" Used for OPRF. Be aware that exponential blinding is less secure than Diffie-Hellman key exchange.

**Native result:** `void`.

**Call shape [`crypto_x25519_inverse`](../crypto.lm2#L27763):**

```lm2
crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2822)

Source: [monocypher.h:201](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L201) · [monocypher.h:204](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L204)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519_inverse](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L204)


<a id="method-capi_ed05323c05397ef7"></a>
## `crypto_x25519_public_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `public_key` | `uint8_t_array_32_parameter` | Destination for the 32-byte X25519 public key derived from the secret scalar. † |
| `secret_key` | `const_uint8_t_array_32_parameter` | 32-byte secret scalar from which the public key is derived. † |

```c
void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )
```

Key exchange (X-25519) ----------------------

Shared secrets are not quite random.
Hash them to derive an actual shared key.

**Native result:** `void`.

**Call shape [`crypto_x25519_public_key`](../crypto.lm2#L27737):**

```lm2
crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1589)

Source: [monocypher.h:187](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L187) · [monocypher.h:192](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L192)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519_public_key](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L192)


<a id="method-capi_5ded4ce4c812af2e"></a>
## `crypto_x25519_to_eddsa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `eddsa` | `uint8_t_array_32_parameter` | Destination for the public key converted to the EdDSA curve representation. † |
| `x25519` | `const_uint8_t_array_32_parameter` | Encoded X25519 public key to convert to EdDSA. † |

```c
void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )
```

Conversion to EdDSA

**Native result:** `void`.

**Call shape [`crypto_x25519_to_eddsa`](../crypto.lm2#L27688):**

```lm2
crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [monocypher.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2389)

Source: [monocypher.h:198](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L198) · [monocypher.h:199](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_x25519_to_eddsa](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)
