# systems:monocypher — method reference

Pinned source version: `4.0.3`. License: BSD-2-Clause OR CC0-1.0.

<a id="example"></a>
## LMX example · `crypto_verify16`

Compare two 16-byte blocks. The first is all zero and the second starts with 1 followed by zeros.

```lm2
SameBlock:
    const: @[]uint8_t: first
    const: @[]uint8_t: second
    return: int
    run:
        int: status := crypto\monocypher\crypto_verify16(first second)
        return: status = 0
```

The library returns −1 for a mismatch. The method tests for a zero status and therefore returns false here.

[`crypto_verify16`](#method-capi_4413cc7f1b85b981)

## Practical examples

- [Authenticate ciphertext and its cleartext header](#scenario-monocypher-authenticated-message)
- [Check BLAKE2b against a known vector and chunked input](#scenario-monocypher-blake2b-stream)
- [Derive the same shared secret at both peers](#scenario-monocypher-shared-secret)
- [Verify a signature and detect a changed message](#scenario-monocypher-signed-message)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_65d0083669bd7a23"></a>
## `crypto_aead_init_djb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const: @[]uint8_t` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const: @[]uint8_t` | 8-byte nonce selecting this authenticated stream under the key. † |

```c
void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_djb`](../crypto.lm2#L25979):**

```lm2
crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
```

**C implementation:** [monocypher.c:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2915)

Source: [monocypher.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-105) · [LMX adapter: crypto.lm2:25971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:105 (monocypher: crypto_aead_init_djb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-105) · [LMX adapter: crypto.lm2:25971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25971)


<a id="method-capi_9d25129663d315e5"></a>
## `crypto_aead_init_ietf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const: @[]uint8_t` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const: @[]uint8_t` | 12-byte nonce selecting this authenticated stream under the key. † |

```c
void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_ietf`](../crypto.lm2#L25992):**

```lm2
crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
```

**C implementation:** [monocypher.c:2923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2923)

Source: [monocypher.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-107) · [LMX adapter: crypto.lm2:25984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25984)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:107 (monocypher: crypto_aead_init_ietf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-107) · [LMX adapter: crypto.lm2:25984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25984)


<a id="method-capi_9651e5e3be7c7a79"></a>
## `crypto_aead_init_x`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `key` | `const: @[]uint8_t` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const: @[]uint8_t` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |

```c
void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )
```

**Native result:** `void`.

**Call shape [`crypto_aead_init_x`](../crypto.lm2#L25966):**

```lm2
crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
```

**C implementation:** [monocypher.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2907)

Source: [monocypher.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-103) · [LMX adapter: crypto.lm2:25958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25958)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:103 (monocypher: crypto_aead_init_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-103) · [LMX adapter: crypto.lm2:25958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25958)


<a id="method-capi_227491c20a823ef3"></a>
## `crypto_aead_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Destination for the encrypted message bytes. † |
| `mac` | `@[]uint8_t` | Destination for the 16-byte message authentication tag. † |
| `key` | `const: @[]uint8_t` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const: @[]uint8_t` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |
| `ad` | `const: @uint8_t` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `plain_text` | `const: @uint8_t` | Original message bytes to encrypt and authenticate. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

```c
void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Call shape [`crypto_aead_lock`](../crypto.lm2#L26421):**

```lm2
crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
```

**C implementation:** [monocypher.c:2963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2963)

Source: [monocypher.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-82) · [LMX adapter: crypto.lm2:26402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26402)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:82 (monocypher: crypto_aead_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-82) · [LMX adapter: crypto.lm2:26402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26402)


<a id="method-capi_0316a740b1025af2"></a>
## `crypto_aead_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `plain_text` | `@uint8_t` | Destination for the decrypted message bytes when authentication succeeds. † |
| `mac` | `const: @[]uint8_t` | Supplied 16-byte authentication tag to verify against the message. † |
| `ad` | `const: @uint8_t` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `cipher_text` | `const: @uint8_t` | Encrypted message bytes to authenticate and decrypt. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

**LMX result type:** `int`.

```c
int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Call shape [`crypto_aead_read`](../crypto.lm2#L26015):**

```lm2
crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
```

**C implementation:** [monocypher.c:2944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2944)

Source: [monocypher.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-115) · [LMX adapter: crypto.lm2:25997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25997)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:115 (monocypher: crypto_aead_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-115) · [LMX adapter: crypto.lm2:25997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25997)


<a id="method-capi_7adfb907ea5532f1"></a>
## `crypto_aead_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_text` | `@uint8_t` | Destination for the decrypted message bytes when authentication succeeds. † |
| `mac` | `const: @[]uint8_t` | Supplied 16-byte authentication tag to verify against the message. † |
| `key` | `const: @[]uint8_t` | 32-byte secret key used to encrypt and authenticate the message. † |
| `nonce` | `const: @[]uint8_t` | 24-byte nonce selecting this XChaCha20 message or stream under the key. † |
| `ad` | `const: @uint8_t` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `cipher_text` | `const: @uint8_t` | Encrypted message bytes to authenticate and decrypt. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

**LMX result type:** `int`.

```c
int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )
```

**Native result:** `int`.

**Call shape [`crypto_aead_unlock`](../crypto.lm2#L26220):**

```lm2
crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
```

**C implementation:** [monocypher.c:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2974)

Source: [monocypher.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-88) · [LMX adapter: crypto.lm2:26200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:88 (monocypher: crypto_aead_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-88) · [LMX adapter: crypto.lm2:26200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26200)

<a id="scenario-monocypher-authenticated-message"></a>
**Authenticate ciphertext and its cleartext header**

Encrypt “launch at dawn” while authenticating a four-byte cleartext header. The key and nonce are fixed inputs for this reproducible example.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherAuthenticatedMessage:
    return: int
    run:
        [32]uint8_t: key
        [24]uint8_t: nonce
        []uint8_t: header := [1 0 2 0]
        []uint8_t: message := [108 97 117 110 99 104 32 97 116 32 100 97 119 110]
        [14]uint8_t: ciphertext
        [14]uint8_t: restored
        [16]uint8_t: tag
        size_t: i := 0
        while: i < 32
            key[i] := i
            i += 1
        i := 0
        while: i < 24
            nonce[i] := 80 + i
            i += 1
        crypto\crypto_aead_lock(@ciphertext[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @message[0] 14)
        int: ok := crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
        if: ok != 0
            ok := Standard\memcmp(@restored[0] @message[0] 14) = 0
        ciphertext[0] ^= 1
        if: crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
            ok := 0
        ciphertext[0] ^= 1
        header[0] ^= 1
        if: crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
            ok := 0
        crypto\crypto_wipe(@key[0] 32)
        crypto\crypto_wipe(@restored[0] 14)
        if: ok = 0
            return: 1
        Standard\puts("monocypher-authenticated-message: ok")
        return: 0
```

The original message authenticates and is recovered. Changing one byte of either the ciphertext or header causes authentication to fail.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3&lang=en&ref=main#line-1)


<a id="method-capi_8a83be9eb1a02676"></a>
## `crypto_aead_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_aead_ctx` | Authenticated-stream state holding the encryption key, nonce and block counter. † |
| `cipher_text` | `@uint8_t` | Destination for the encrypted message bytes. † |
| `mac` | `@[]uint8_t` | Destination for the 16-byte message authentication tag. † |
| `ad` | `const: @uint8_t` | Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. † |
| `ad_size` | `size_t` | Length or extent of the data referenced by `ad`. † |
| `plain_text` | `const: @uint8_t` | Original message bytes to encrypt and authenticate. † |
| `text_size` | `size_t` | Length of the plaintext and ciphertext buffers in bytes. † |

```c
void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )
```

**Native result:** `void`.

**Call shape [`crypto_aead_write`](../crypto.lm2#L26037):**

```lm2
crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
```

**C implementation:** [monocypher.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2931)

Source: [monocypher.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-110) · [LMX adapter: crypto.lm2:26020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26020)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:110 (monocypher: crypto_aead_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-110) · [LMX adapter: crypto.lm2:26020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26020)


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

**Call shape [`crypto_argon2`](../crypto.lm2#L26397):**

```lm2
crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
```

**C implementation:** [monocypher.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-749)

Source: [monocypher.h:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-181) · [LMX adapter: crypto.lm2:26383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26383)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:181 (monocypher: crypto_argon2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-181) · [LMX adapter: crypto.lm2:26383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26383)


<a id="method-capi_5e60129d361b6c2e"></a>
## `crypto_blake2b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@uint8_t` | Destination buffer receiving the BLAKE2b digest of the selected length. † |
| `hash_size` | `size_t` | Length or extent of the data referenced by `hash`. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b`](../crypto.lm2#L26317):**

```lm2
crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
```

**C implementation:** [monocypher.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-650)

Source: [monocypher.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-126) · [LMX adapter: crypto.lm2:26306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26306)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:126 (monocypher: crypto_blake2b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-126) · [LMX adapter: crypto.lm2:26306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26306)

<a id="scenario-monocypher-blake2b-stream"></a>
**Check BLAKE2b against a known vector and chunked input**

Compute a 32-byte BLAKE2b of “abc” in one call and with two updates: “a”, then “bc”.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherBlake2bStream:
    return: int
    run:
        []uint8_t: message := [97 98 99]
        []uint8_t: expected := [0xbd 0xdd 0x81 0x3c 0x63 0x42 0x39 0x72 0x31 0x71 0xef 0x3f 0xee 0x98 0x57 0x9b 0x94 0x96 0x4e 0x3b 0xb1 0xcb 0x3e 0x42 0x72 0x62 0xc8 0xc0 0x68 0xd5 0x23 0x19]
        [32]uint8_t: direct
        [32]uint8_t: streamed
        crypto\monocypher\crypto_blake2b_ctx: state
        crypto\crypto_blake2b(@direct[0] 32 @message[0] 3)
        crypto\crypto_blake2b_init(@state 32)
        crypto\crypto_blake2b_update(@state @message[0] 1)
        crypto\crypto_blake2b_update(@state @message[1] 2)
        crypto\crypto_blake2b_final(@state @streamed[0])
        if: crypto\crypto_verify32(@direct[0] @expected[0]) != 0
            return: 1
        if: crypto\crypto_verify32(@streamed[0] @expected[0]) != 0
            return: 1
        Standard\puts("monocypher-blake2b-stream: ok")
        return: 0
```

Both paths match the known digest beginning BDDD813C. The digest size is chosen at initialization, and final completes the stream state.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.lm3&lang=en&ref=main#line-1)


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

**Call shape [`crypto_blake2b_final`](../crypto.lm2#L26064):**

```lm2
crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
```

**C implementation:** [monocypher.c:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-628)

Source: [monocypher.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-149) · [LMX adapter: crypto.lm2:26057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26057)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:149 (monocypher: crypto_blake2b_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-149) · [LMX adapter: crypto.lm2:26057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26057)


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

**Call shape [`crypto_blake2b_init`](../crypto.lm2#L26076):**

```lm2
crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
```

**C implementation:** [monocypher.c:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-555)

Source: [monocypher.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-144) · [LMX adapter: crypto.lm2:26069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26069)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:144 (monocypher: crypto_blake2b_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-144) · [LMX adapter: crypto.lm2:26069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26069)


<a id="method-capi_8951e2d212bfaa25"></a>
## `crypto_blake2b_keyed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@uint8_t` | Destination buffer receiving the BLAKE2b digest of the selected length. † |
| `hash_size` | `size_t` | Length or extent of the data referenced by `hash`. † |
| `key` | `const: @uint8_t` | Secret key bytes for the keyed BLAKE2b calculation. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_keyed`](../crypto.lm2#L26360):**

```lm2
crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
```

**C implementation:** [monocypher.c:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-640)

Source: [monocypher.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26345)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:129 (monocypher: crypto_blake2b_keyed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26345)


<a id="method-capi_e88c50881d8249e9"></a>
## `crypto_blake2b_keyed_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `hash_size` | `size_t` | Requested BLAKE2b digest length in bytes. † |
| `key` | `const: @uint8_t` | Secret key bytes for the keyed BLAKE2b calculation. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |

```c
void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_keyed_init`](../crypto.lm2#L26092):**

```lm2
crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
```

**C implementation:** [monocypher.c:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-531)

Source: [monocypher.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-145) · [LMX adapter: crypto.lm2:26081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:145 (monocypher: crypto_blake2b_keyed_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-145) · [LMX adapter: crypto.lm2:26081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26081)


<a id="method-capi_4e926c77875958ce"></a>
## `crypto_blake2b_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_blake2b_ctx` | Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_blake2b_update`](../crypto.lm2#L26052):**

```lm2
crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
```

**C implementation:** [monocypher.c:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-560)

Source: [monocypher.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-147) · [LMX adapter: crypto.lm2:26042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26042)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:147 (monocypher: crypto_blake2b_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-147) · [LMX adapter: crypto.lm2:26042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26042)


<a id="method-capi_de3740ee022f0358"></a>
## `crypto_chacha20_djb`

ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 8-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const: @uint8_t` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const: @[]uint8_t` | Readable 32-byte secret key. |
| `nonce` | `const: @[]uint8_t` | Readable 8-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint64_t` | Initial 64-byte block index, represented by uint64_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint64_t`.

```c
uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )
```

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

**Call shape [`crypto_chacha20_djb`](../crypto.lm2#L26274):**

```lm2
crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Details from the library documentation</summary>

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

</details>

**C implementation:** [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-220)

Source: [monocypher.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-220) · [monocypher.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-256) · [LMX adapter: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26252) · [monocypher.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-254) · [LMX adapter: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26252)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:256 (monocypher: crypto_chacha20_djb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-256) · [LMX adapter: crypto.lm2:26252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26252)


<a id="method-capi_3ad2ad99796abd31"></a>
## `crypto_chacha20_h`

HChaCha20 derives a 32-byte output from a 32-byte key and 16-byte input. The XChaCha20 implementation uses it to obtain its subkey before calling ChaCha20.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@[]uint8_t` | Writable 32-byte destination. |
| `key` | `const: @[]uint8_t` | Readable 32-byte key. |
| `in` | `const: @[]uint8_t` | Readable 16-byte input used in the initial ChaCha20 state. |

```c
void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )
```

**Result:** No C return value; the result is written to out.

**Call shape [`crypto_chacha20_h`](../crypto.lm2#L26579):**

```lm2
crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
```

<details>
<summary>Details from the library documentation</summary>

This is a specialized construction, not a general-purpose hash. See the [official HChaCha20 usage section](https://monocypher.org/manual/chacha20) for its intended use.

</details>

**C implementation:** [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-205)

Source: [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288) · [monocypher.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-205) · [monocypher.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-250) · [LMX adapter: crypto.lm2:26568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26568)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:250 (monocypher: crypto_chacha20_h)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-250) · [LMX adapter: crypto.lm2:26568](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26568)


<a id="method-capi_bfa8ba0694e99bdb"></a>
## `crypto_chacha20_ietf`

ChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 12-byte nonce and a 32-bit block counter. A null plain_text requests the raw stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const: @uint8_t` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const: @[]uint8_t` | Readable 32-byte secret key. |
| `nonce` | `const: @[]uint8_t` | Readable 12-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint32_t` | Initial 64-byte block index, represented by uint32_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint32_t`.

```c
uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )
```

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

**Call shape [`crypto_chacha20_ietf`](../crypto.lm2#L26247):**

```lm2
crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Details from the library documentation</summary>

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

</details>

**C implementation:** [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-279)

Source: [monocypher.c:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-279) · [monocypher.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-262) · [LMX adapter: crypto.lm2:26225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26225)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:262 (monocypher: crypto_chacha20_ietf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-262) · [LMX adapter: crypto.lm2:26225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26225)


<a id="method-capi_013c815f79d9dcfb"></a>
## `crypto_chacha20_x`

XChaCha20 transforms text by XOR with a key/nonce-derived stream. The same operation decrypts it. This variant uses a 24-byte nonce and a 64-bit block counter. A null plain_text requests the raw stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cipher_text` | `@uint8_t` | Writable destination for text_size bytes. It may equal plain_text; otherwise their regions must not overlap. |
| `plain_text` | `const: @uint8_t` | Readable input of text_size bytes, or native null for zero input. |
| `text_size` | `size_t` | Number of bytes to read and write. The last partial 64-byte block consumes a whole counter value. |
| `key` | `const: @[]uint8_t` | Readable 32-byte secret key. |
| `nonce` | `const: @[]uint8_t` | Readable 24-byte nonce; keep the key/nonce stream position unique across distinct messages. |
| `ctr` | `uint64_t` | Initial 64-byte block index, represented by uint64_t. Ensure the selected range does not wrap. |

**LMX result type:** `uint64_t`.

```c
uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )
```

**Result:** The next block counter: initial ctr plus ceil(text_size / 64), in the declared unsigned counter type. It is not an authentication result.

**Call shape [`crypto_chacha20_x`](../crypto.lm2#L26301):**

```lm2
crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
```

<details>
<summary>Details from the library documentation</summary>

The retained header identifies this as unauthenticated encryption. The [official ChaCha20 manual](https://monocypher.org/manual/chacha20) explains nonce selection, incremental use and authentication. Native buffers must remain valid for the call.

</details>

**C implementation:** [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288)

Source: [monocypher.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-288) · [monocypher.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-268) · [LMX adapter: crypto.lm2:26279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26279)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:268 (monocypher: crypto_chacha20_x)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-268) · [LMX adapter: crypto.lm2:26279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26279)


<a id="method-capi_6149a30314b9161b"></a>
## `crypto_ed25519_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const: @[]uint8_t` | Signer's 32-byte public key used to verify the signature. † |
| `message` | `const: @uint8_t` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `int`.

```c
int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Call shape [`crypto_ed25519_check`](../crypto.lm2#L25934):**

```lm2
crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-475)

Source: [monocypher-ed25519.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-124) · [LMX adapter: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:124 (monocypher: crypto_ed25519_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-124) · [LMX adapter: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)


<a id="method-capi_4b0dd7136ba9083e"></a>
## `crypto_ed25519_key_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secret_key` | `@[]uint8_t` | Destination for the generated 64-byte signing secret-key representation. † |
| `public_key` | `@[]uint8_t` | Destination for the generated 32-byte signing public key. † |
| `seed` | `@[]uint8_t` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_ed25519_key_pair`](../crypto.lm2#L26687):**

```lm2
crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
```

**C implementation:** [monocypher-ed25519.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-417)

Source: [monocypher-ed25519.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-118) · [LMX adapter: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:118 (monocypher: crypto_ed25519_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-118) · [LMX adapter: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)


<a id="method-capi_a78da4aa22380e2d"></a>
## `crypto_ed25519_ph_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const: @[]uint8_t` | Signer's 32-byte public key used to verify the signature. † |
| `message_hash` | `const: @[]uint8_t` | 64-byte precomputed SHA-512 digest of the message for the prehash signature variant. † |

**LMX result type:** `int`.

```c
int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )
```

**Native result:** `int`.

**Call shape [`crypto_ed25519_ph_check`](../crypto.lm2#L25903):**

```lm2
crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
```

**C implementation:** [monocypher-ed25519.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-492)

Source: [monocypher-ed25519.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-132) · [LMX adapter: crypto.lm2:25893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25893)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:132 (monocypher: crypto_ed25519_ph_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-132) · [LMX adapter: crypto.lm2:25893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25893)


<a id="method-capi_a587bd3d7d067776"></a>
## `crypto_ed25519_ph_sign`

Pre-hash variants

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `@[]uint8_t` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const: @[]uint8_t` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message_hash` | `const: @[]uint8_t` | 64-byte precomputed SHA-512 digest of the message for the prehash signature variant. † |

```c
void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_ed25519_ph_sign`](../crypto.lm2#L26642):**

```lm2
crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
```

**C implementation:** [monocypher-ed25519.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-485)

Source: [monocypher-ed25519.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-128) · [LMX adapter: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632) · [monocypher-ed25519.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:129 (monocypher: crypto_ed25519_ph_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632)


<a id="method-capi_01844052d53afd94"></a>
## `crypto_ed25519_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `@[]uint8_t` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const: @[]uint8_t` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message` | `const: @uint8_t` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_ed25519_sign`](../crypto.lm2#L26619):**

```lm2
crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-469)

Source: [monocypher-ed25519.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-121) · [LMX adapter: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:121 (monocypher: crypto_ed25519_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-121) · [LMX adapter: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)


<a id="method-capi_b2fea0e053aea5d6"></a>
## `crypto_eddsa_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const: @[]uint8_t` | Signer's 32-byte public key used to verify the signature. † |
| `message` | `const: @uint8_t` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `int`.

```c
int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `int`.

**Call shape [`crypto_eddsa_check`](../crypto.lm2#L25942):**

```lm2
crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
```

**C implementation:** [monocypher.c:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2363)

Source: [monocypher.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-225) · [LMX adapter: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:225 (monocypher: crypto_eddsa_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-225) · [LMX adapter: crypto.lm2:25923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

<a id="scenario-monocypher-signed-message"></a>
**Verify a signature and detect a changed message**

Derive a Monocypher EdDSA key pair from a fixed seed and sign the four bytes “pay:”. Verification uses only the public key.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherSignedMessage:
    return: int
    run:
        [32]uint8_t: seed
        [64]uint8_t: secret
        [32]uint8_t: publicKey
        [64]uint8_t: signature
        []uint8_t: message := [112 97 121 58]
        size_t: i := 0
        while: i < 32
            seed[i] := i + 7
            i += 1
        crypto\crypto_eddsa_key_pair(@secret[0] @publicKey[0] @seed[0])
        crypto\crypto_eddsa_sign(@signature[0] @secret[0] @message[0] 4)
        int: ok := crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
        message[0] ^= 1
        if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
            ok := 0
        message[0] ^= 1
        signature[12] ^= 1
        if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
            ok := 0
        crypto\crypto_wipe(@secret[0] 64)
        crypto\crypto_wipe(@seed[0] 32)
        if: ok = 0
            return: 1
        Standard\puts("monocypher-signed-message: ok")
        return: 0
```

The original message is accepted; changing either the message or signature is rejected. Wipe the temporary secret-key buffer afterwards.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.lm3&lang=en&ref=main#line-1)


<a id="method-capi_dae24583143a317a"></a>
## `crypto_eddsa_check_equation`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `const: @[]uint8_t` | 64-byte digital signature whose validity is checked. † |
| `public_key` | `const: @[]uint8_t` | Signer's 32-byte public key used to verify the signature. † |
| `h_ram` | `const: @[]uint8_t` | Reduced 32-byte challenge scalar derived from the signature commitment, public key and message. † |

**LMX result type:** `int`.

```c
int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )
```

**Native result:** `int`.

**Call shape [`crypto_eddsa_check_equation`](../crypto.lm2#L25918):**

```lm2
crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
```

**C implementation:** [monocypher.c:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2000)

Source: [monocypher.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-240) · [LMX adapter: crypto.lm2:25908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25908)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:240 (monocypher: crypto_eddsa_check_equation)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-240) · [LMX adapter: crypto.lm2:25908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25908)


<a id="method-capi_8b14b575f514e503"></a>
## `crypto_eddsa_key_pair`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secret_key` | `@[]uint8_t` | Destination for the generated 64-byte signing secret-key representation. † |
| `public_key` | `@[]uint8_t` | Destination for the generated 32-byte signing public key. † |
| `seed` | `@[]uint8_t` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_key_pair`](../crypto.lm2#L26694):**

```lm2
crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
```

**C implementation:** [monocypher.c:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2248)

Source: [monocypher.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-219) · [LMX adapter: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:219 (monocypher: crypto_eddsa_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-219) · [LMX adapter: crypto.lm2:26679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)


<a id="method-capi_00f4586875e3d90b"></a>
## `crypto_eddsa_mul_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@[]uint8_t` | Destination for the scalar (a × b + c) reduced modulo the group order. † |
| `a` | `const: @[]uint8_t` | One of the two input scalar factors in (a × b + c). † |
| `b` | `const: @[]uint8_t` | One of the two input scalar factors in (a × b + c). † |
| `c` | `const: @[]uint8_t` | Input scalar added to the product a × b before reduction. † |

```c
void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_mul_add`](../crypto.lm2#L26563):**

```lm2
crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
```

**C implementation:** [monocypher.c:1699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1699)

Source: [monocypher.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-235) · [LMX adapter: crypto.lm2:26553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:235 (monocypher: crypto_eddsa_mul_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-235) · [LMX adapter: crypto.lm2:26553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26553)


<a id="method-capi_4be0922f97fad5d2"></a>
## `crypto_eddsa_reduce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reduced` | `@[]uint8_t` | Destination for the 32-byte little-endian scalar reduced modulo the group order. † |
| `expanded` | `const: @[]uint8_t` | Input 64-byte little-endian integer to reduce modulo the group order. † |

```c
void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_reduce`](../crypto.lm2#L26604):**

```lm2
crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
```

**C implementation:** [monocypher.c:1690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1690)

Source: [monocypher.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-234) · [LMX adapter: crypto.lm2:26598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26598)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:234 (monocypher: crypto_eddsa_reduce)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-234) · [LMX adapter: crypto.lm2:26598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26598)


<a id="method-capi_b08c4fc83c8e243d"></a>
## `crypto_eddsa_scalarbase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `point` | `@[]uint8_t` | Destination for the encoded curve point obtained by multiplying the base point by scalar. † |
| `scalar` | `const: @[]uint8_t` | 32-byte scalar multiplier of the curve's base point. † |

```c
void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_scalarbase`](../crypto.lm2#L26499):**

```lm2
crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
```

**C implementation:** [monocypher.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2240)

Source: [monocypher.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-239) · [LMX adapter: crypto.lm2:26492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26492)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:239 (monocypher: crypto_eddsa_scalarbase)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-239) · [LMX adapter: crypto.lm2:26492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26492)


<a id="method-capi_b38ee4947a17e7c4"></a>
## `crypto_eddsa_sign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signature` | `@[]uint8_t` | Destination for the 64-byte digital signature. † |
| `secret_key` | `const: @[]uint8_t` | Signer's 64-byte secret-key representation used to create the signature. † |
| `message` | `const: @uint8_t` | Original message bytes to sign or whose signature is being verified. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_sign`](../crypto.lm2#L26627):**

```lm2
crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
```

**C implementation:** [monocypher.c:2335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2335)

Source: [monocypher.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-222) · [LMX adapter: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:222 (monocypher: crypto_eddsa_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-222) · [LMX adapter: crypto.lm2:26609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)


<a id="method-capi_1a96c4d4019746d8"></a>
## `crypto_eddsa_to_x25519`

Conversion to X25519

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x25519` | `@[]uint8_t` | Destination for the public key converted to the X25519 curve representation. † |
| `eddsa` | `const: @[]uint8_t` | Encoded EdDSA public key to convert to X25519. † |

```c
void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_to_x25519`](../crypto.lm2#L26521):**

```lm2
crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
```

**C implementation:** [monocypher.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2374)

Source: [monocypher.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-229) · [LMX adapter: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514) · [monocypher.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-230) · [LMX adapter: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:230 (monocypher: crypto_eddsa_to_x25519)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-230) · [LMX adapter: crypto.lm2:26514](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514)


<a id="method-capi_afb124e58d90502c"></a>
## `crypto_eddsa_trim_scalar`

EdDSA building blocks

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@[]uint8_t` | Destination for the scalar after applying the EdDSA bit-clamping rules. † |
| `in` | `const: @[]uint8_t` | Input scalar bytes to which the EdDSA bit-clamping rules are applied. † |

```c
void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_eddsa_trim_scalar`](../crypto.lm2#L26471):**

```lm2
crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
```

**C implementation:** [monocypher.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1501)

Source: [monocypher.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-232) · [LMX adapter: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464) · [monocypher.h:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-233) · [LMX adapter: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:233 (monocypher: crypto_eddsa_trim_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-233) · [LMX adapter: crypto.lm2:26464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464)


<a id="method-capi_cce8dc061933a130"></a>
## `crypto_elligator_key_pair`

Easy to use key pair generation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hidden` | `@[]uint8_t` | Destination for the 32-byte Elligator representative of the public curve point. † |
| `secret_key` | `@[]uint8_t` | Destination for the 32-byte secret scalar paired with the hidden public-key representative. † |
| `seed` | `@[]uint8_t` | Mutable 32-byte random seed from which the key pair is derived. † |

```c
void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_elligator_key_pair`](../crypto.lm2#L26720):**

```lm2
crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
```

**C implementation:** [monocypher.c:2746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2746)

Source: [monocypher.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-313) · [LMX adapter: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710) · [monocypher.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-314) · [LMX adapter: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:314 (monocypher: crypto_elligator_key_pair)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-314) · [LMX adapter: crypto.lm2:26710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710)


<a id="method-capi_df3d146475a350d5"></a>
## `crypto_elligator_map`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curve` | `@[]uint8_t` | Destination for the encoded curve point mapped from the hidden representative. † |
| `hidden` | `const: @[]uint8_t` | 32-byte Elligator representative to map to a curve point. † |

```c
void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_elligator_map`](../crypto.lm2#L26449):**

```lm2
crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
```

**C implementation:** [monocypher.c:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2655)

Source: [monocypher.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-309) · [LMX adapter: crypto.lm2:26443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26443)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:309 (monocypher: crypto_elligator_map)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-309) · [LMX adapter: crypto.lm2:26443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26443)


<a id="method-capi_96bd24b8a048b54f"></a>
## `crypto_elligator_rev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hidden` | `@[]uint8_t` | Destination for the 32-byte Elligator representative of the public curve point. † |
| `curve` | `const: @[]uint8_t` | Encoded curve point for which an Elligator representative is sought. † |
| `tweak` | `uint8_t` | Bit choices selecting an inverse representative and the two padding bits of its encoding. † |

**LMX result type:** `int`.

```c
int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )
```

**Native result:** `int`.

**Call shape [`crypto_elligator_rev`](../crypto.lm2#L26593):**

```lm2
crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
```

**C implementation:** [monocypher.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2715)

Source: [monocypher.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-310) · [LMX adapter: crypto.lm2:26584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26584)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:310 (monocypher: crypto_elligator_rev)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-310) · [LMX adapter: crypto.lm2:26584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26584)


<a id="method-capi_e42d998e7a39d1a6"></a>
## `crypto_poly1305`

Poly 1305 ---------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mac` | `@[]uint8_t` | Destination for the 16-byte Poly1305 message authentication tag. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |
| `key` | `const: @[]uint8_t` | 32-byte one-time authentication key for Poly1305. † |

```c
void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305`](../crypto.lm2#L26438):**

```lm2
crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
```

<details>
<summary>Details from the library documentation</summary>

This is a *one time* authenticator.
Disclosing the mac reveals the key.
See crypto_lock() on how to use it properly.

Direct interface

</details>

**C implementation:** [monocypher.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-443)

Source: [monocypher.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-276) · [LMX adapter: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26426) · [monocypher.h:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-284) · [LMX adapter: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:284 (monocypher: crypto_poly1305)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-284) · [LMX adapter: crypto.lm2:26426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26426)


<a id="method-capi_3d051ae3f26dc6ff"></a>
## `crypto_poly1305_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `mac` | `@[]uint8_t` | Destination for the 16-byte Poly1305 message authentication tag. † |

```c
void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_final`](../crypto.lm2#L26131):**

```lm2
crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
```

**C implementation:** [monocypher.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-414)

Source: [monocypher.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-302) · [LMX adapter: crypto.lm2:26124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:302 (monocypher: crypto_poly1305_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-302) · [LMX adapter: crypto.lm2:26124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26124)


<a id="method-capi_b62de33bdd3f09f5"></a>
## `crypto_poly1305_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `key` | `const: @[]uint8_t` | 32-byte one-time authentication key for Poly1305. † |

```c
void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_init`](../crypto.lm2#L26104):**

```lm2
crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
```

**C implementation:** [monocypher.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-367)

Source: [monocypher.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-299) · [LMX adapter: crypto.lm2:26097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26097)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:299 (monocypher: crypto_poly1305_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-299) · [LMX adapter: crypto.lm2:26097](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26097)


<a id="method-capi_1d5b01688ef6eb2c"></a>
## `crypto_poly1305_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_poly1305_ctx` | Incremental Poly1305 state containing the accumulator, key material and partially filled message block. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_poly1305_update`](../crypto.lm2#L26119):**

```lm2
crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
```

**C implementation:** [monocypher.c:378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-378)

Source: [monocypher.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-300) · [LMX adapter: crypto.lm2:26109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26109)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:300 (monocypher: crypto_poly1305_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-300) · [LMX adapter: crypto.lm2:26109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26109)


<a id="method-capi_e861f9254ba496e9"></a>
## `crypto_sha512`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `@[]uint8_t` | Destination for the 64-byte SHA-512 digest. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512`](../crypto.lm2#L26656):**

```lm2
crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-304)

Source: [monocypher-ed25519.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-90) · [LMX adapter: crypto.lm2:26647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26647)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:90 (monocypher: crypto_sha512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-90) · [LMX adapter: crypto.lm2:26647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26647)


<a id="method-capi_a027cc20a641bf6a"></a>
## `crypto_sha512_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |
| `hash` | `@[]uint8_t` | Destination for the 64-byte SHA-512 digest. † |

```c
void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_final`](../crypto.lm2#L26158):**

```lm2
crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
```

**C implementation:** [monocypher-ed25519.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-275)

Source: [monocypher-ed25519.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-89) · [LMX adapter: crypto.lm2:26151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26151)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:89 (monocypher: crypto_sha512_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-89) · [LMX adapter: crypto.lm2:26151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26151)


<a id="method-capi_878bb623edff5862"></a>
## `crypto_sha512_hkdf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `okm` | `@uint8_t` | Destination for the derived output key material. † |
| `okm_size` | `size_t` | Length or extent of the data referenced by `okm`. † |
| `ikm` | `const: @uint8_t` | Input key material from which HKDF extracts a pseudorandom key. † |
| `ikm_size` | `size_t` | Length or extent of the data referenced by `ikm`. † |
| `salt` | `const: @uint8_t` | Salt bytes used during the HKDF extraction stage. † |
| `salt_size` | `size_t` | Length or extent of the data referenced by `salt`. † |
| `info` | `const: @uint8_t` | Application-specific context bytes that distinguish the derived key's purpose. † |
| `info_size` | `size_t` | Length or extent of the data referenced by `info`. † |

```c
void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hkdf`](../crypto.lm2#L26340):**

```lm2
crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
```

**C implementation:** [monocypher-ed25519.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-399)

Source: [monocypher-ed25519.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-109) · [LMX adapter: crypto.lm2:26322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26322)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [C source: monocypher-ed25519.h:109 (monocypher: crypto_sha512_hkdf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-109) · [LMX adapter: crypto.lm2:26322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26322)


<a id="method-capi_69de428f899daf0e"></a>
## `crypto_sha512_hkdf_expand`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `okm` | `@uint8_t` | Destination for the derived output key material. † |
| `okm_size` | `size_t` | Length or extent of the data referenced by `okm`. † |
| `prk` | `const: @uint8_t` | Pseudorandom key produced by the HKDF extraction stage. † |
| `prk_size` | `size_t` | Length or extent of the data referenced by `prk`. † |
| `info` | `const: @uint8_t` | Application-specific context bytes that distinguish the derived key's purpose. † |
| `info_size` | `size_t` | Length or extent of the data referenced by `info`. † |

```c
void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hkdf_expand`](../crypto.lm2#L26378):**

```lm2
crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
```

**C implementation:** [monocypher-ed25519.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-366)

Source: [monocypher-ed25519.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-106) · [LMX adapter: crypto.lm2:26364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26364)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [C source: monocypher-ed25519.h:106 (monocypher: crypto_sha512_hkdf_expand)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-106) · [LMX adapter: crypto.lm2:26364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26364)


<a id="method-capi_cf86fd4fb260b8f1"></a>
## `crypto_sha512_hmac`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hmac` | `@[]uint8_t` | Destination for the 64-byte HMAC-SHA-512 authentication code. † |
| `key` | `const: @uint8_t` | Secret key bytes used by HMAC-SHA-512. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac`](../crypto.lm2#L26674):**

```lm2
crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-354)

Source: [monocypher-ed25519.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-100) · [LMX adapter: crypto.lm2:26661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26661)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:100 (monocypher: crypto_sha512_hmac)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-100) · [LMX adapter: crypto.lm2:26661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26661)


<a id="method-capi_05e5221c2744eeae"></a>
## `crypto_sha512_hmac_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `hmac` | `@[]uint8_t` | Destination for the 64-byte HMAC-SHA-512 authentication code. † |

```c
void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_final`](../crypto.lm2#L26195):**

```lm2
crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
```

**C implementation:** [monocypher-ed25519.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-338)

Source: [monocypher-ed25519.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-99) · [LMX adapter: crypto.lm2:26189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26189)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:99 (monocypher: crypto_sha512_hmac_final)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-99) · [LMX adapter: crypto.lm2:26189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26189)


<a id="method-capi_0feee801d7e96315"></a>
## `crypto_sha512_hmac_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `key` | `const: @uint8_t` | Secret key bytes used by HMAC-SHA-512. † |
| `key_size` | `size_t` | Length or extent of the data referenced by `key`. † |

```c
void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_init`](../crypto.lm2#L26171):**

```lm2
crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
```

**C implementation:** [monocypher-ed25519.c:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-315)

Source: [monocypher-ed25519.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-95) · [LMX adapter: crypto.lm2:26163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26163)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:95 (monocypher: crypto_sha512_hmac_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-95) · [LMX adapter: crypto.lm2:26163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26163)


<a id="method-capi_9d7fec1b59857b41"></a>
## `crypto_sha512_hmac_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_hmac_ctx` | Incremental HMAC-SHA-512 state containing the keyed hash calculation. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_hmac_update`](../crypto.lm2#L26184):**

```lm2
crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-332)

Source: [monocypher-ed25519.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-97) · [LMX adapter: crypto.lm2:26175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:97 (monocypher: crypto_sha512_hmac_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-97) · [LMX adapter: crypto.lm2:26175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26175)


<a id="method-capi_485f062d722ec821"></a>
## `crypto_sha512_init`

SHA 512 -------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |

```c
void crypto_sha512_init ( crypto_sha512_ctx * ctx )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_init`](../crypto.lm2#L26705):**

```lm2
crypto\monocypher\crypto_sha512_init(input_ctx)
```

**C implementation:** [monocypher-ed25519.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-196)

Source: [monocypher-ed25519.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-84) · [LMX adapter: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699) · [monocypher-ed25519.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-86) · [LMX adapter: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:86 (monocypher: crypto_sha512_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-86) · [LMX adapter: crypto.lm2:26699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699)


<a id="method-capi_6533ea3b35cd76ef"></a>
## `crypto_sha512_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@crypto_sha512_ctx` | Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. † |
| `message` | `const: @uint8_t` | Message bytes, or the next message fragment, incorporated into the hash or authenticator. † |
| `message_size` | `size_t` | Length or extent of the data referenced by `message`. † |

```c
void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )
```

**Native result:** `void`.

**Call shape [`crypto_sha512_update`](../crypto.lm2#L26146):**

```lm2
crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
```

**C implementation:** [monocypher-ed25519.c:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-212)

Source: [monocypher-ed25519.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-87) · [LMX adapter: crypto.lm2:26136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26136)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:87 (monocypher: crypto_sha512_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-87) · [LMX adapter: crypto.lm2:26136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26136)


<a id="method-capi_4413cc7f1b85b981"></a>
## `crypto_verify16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify16`](../crypto.lm2#L25784):**

```lm2
crypto\monocypher\crypto_verify16(input_a input_b)
```

**C implementation:** [monocypher.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-160)

Source: [monocypher.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-70) · [LMX adapter: crypto.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25777)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:70 (monocypher: crypto_verify16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-70) · [LMX adapter: crypto.lm2:25777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25777)


<a id="method-capi_b5bd910ce5815e10"></a>
## `crypto_verify32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify32`](../crypto.lm2#L25796):**

```lm2
crypto\monocypher\crypto_verify32(input_a input_b)
```

**C implementation:** [monocypher.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-161)

Source: [monocypher.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-71) · [LMX adapter: crypto.lm2:25789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25789)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:71 (monocypher: crypto_verify32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-71) · [LMX adapter: crypto.lm2:25789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25789)


<a id="method-capi_ef1a6a609a38235d"></a>
## `crypto_verify64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |
| `b` | `const: @[]uint8_t` | One of the two fixed-length byte sequences compared for equality. † |

**LMX result type:** `int`.

```c
int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )
```

**Native result:** `int`.

**Call shape [`crypto_verify64`](../crypto.lm2#L25808):**

```lm2
crypto\monocypher\crypto_verify64(input_a input_b)
```

**C implementation:** [monocypher.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-162)

Source: [monocypher.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-72) · [LMX adapter: crypto.lm2:25801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25801)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:72 (monocypher: crypto_verify64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-72) · [LMX adapter: crypto.lm2:25801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25801)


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

**Call shape [`crypto_wipe`](../crypto.lm2#L25953):**

```lm2
crypto\monocypher\crypto_wipe(input_secret input_size)
```

**C implementation:** [monocypher.c:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-164)

Source: [monocypher.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-77) · [LMX adapter: crypto.lm2:25947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25947)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:77 (monocypher: crypto_wipe)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-77) · [LMX adapter: crypto.lm2:25947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25947)


<a id="method-capi_fcbcd438516c5b1d"></a>
## `crypto_x25519`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `raw_shared_secret` | `@[]uint8_t` | Destination for the raw 32-byte shared curve value before key derivation. † |
| `your_secret_key` | `const: @[]uint8_t` | Local participant's 32-byte secret scalar. † |
| `their_public_key` | `const: @[]uint8_t` | Remote participant's 32-byte encoded public curve point. † |

```c
void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519`](../crypto.lm2#L26548):**

```lm2
crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
```

**C implementation:** [monocypher.c:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1578)

Source: [monocypher.h:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-194) · [LMX adapter: crypto.lm2:26540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26540)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:194 (monocypher: crypto_x25519)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-194) · [LMX adapter: crypto.lm2:26540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26540)

<a id="scenario-monocypher-shared-secret"></a>
**Derive the same shared secret at both peers**

Derive X25519 public keys for two fixed secret keys. Each peer combines its own secret key with the other peer’s public key.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/crypto.lm2"

MonocypherSharedSecret:
    return: int
    run:
        [32]uint8_t: alice
        [32]uint8_t: bob
        [32]uint8_t: alicePublic
        [32]uint8_t: bobPublic
        [32]uint8_t: left
        [32]uint8_t: right
        [32]uint8_t: leftKey
        [32]uint8_t: rightKey
        [32]uint8_t: zero
        size_t: i := 0
        while: i < 32
            alice[i] := i + 1
            bob[i] := 64 - i
            zero[i] := 0
            i += 1
        crypto\crypto_x25519_public_key(@alicePublic[0] @alice[0])
        crypto\crypto_x25519_public_key(@bobPublic[0] @bob[0])
        crypto\crypto_x25519(@left[0] @alice[0] @bobPublic[0])
        crypto\crypto_x25519(@right[0] @bob[0] @alicePublic[0])
        int: ok := crypto\crypto_verify32(@left[0] @right[0]) = 0 && crypto\crypto_verify32(@left[0] @zero[0]) != 0
        crypto\crypto_blake2b(@leftKey[0] 32 @left[0] 32)
        crypto\crypto_blake2b(@rightKey[0] 32 @right[0] 32)
        if: crypto\crypto_verify32(@leftKey[0] @rightKey[0]) != 0
            ok := 0
        crypto\crypto_wipe(@alice[0] 32)
        crypto\crypto_wipe(@bob[0] 32)
        crypto\crypto_wipe(@left[0] 32)
        crypto\crypto_wipe(@right[0] 32)
        crypto\crypto_wipe(@leftKey[0] 32)
        crypto\crypto_wipe(@rightKey[0] 32)
        if: ok = 0 || crypto\crypto_verify32(@alice[0] @zero[0]) != 0
            return: 1
        Standard\puts("monocypher-shared-secret: ok")
        return: 0
```

Both peers obtain the same nonzero shared secret and then the same 32-byte BLAKE2b result. Temporary secret material is wiped after comparison.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.lm3&lang=en&ref=main#line-1)


<a id="method-capi_1016e58fc612ff24"></a>
## `crypto_x25519_dirty_fast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pk` | `@[]uint8_t` | Destination for the public curve point suitable for Elligator reverse mapping. † |
| `sk` | `const: @[]uint8_t` | Secret scalar used by the Elligator-compatible public-key calculation. † |

```c
void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_dirty_fast`](../crypto.lm2#L26481):**

```lm2
crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
```

**C implementation:** [monocypher.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2558)

Source: [monocypher.h:212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-212) · [LMX adapter: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:212 (monocypher: crypto_x25519_dirty_fast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-212) · [LMX adapter: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26475)


<a id="method-capi_bff702dac6edc445"></a>
## `crypto_x25519_dirty_small`

"Dirty" versions of x25519_public_key(). Use with crypto_elligator_rev(). Leaks 3 bits of the private key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pk` | `@[]uint8_t` | Destination for the public curve point suitable for Elligator reverse mapping. † |
| `sk` | `const: @[]uint8_t` | Secret scalar used by the Elligator-compatible public-key calculation. † |

```c
void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_dirty_small`](../crypto.lm2#L26488):**

```lm2
crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
```

**C implementation:** [monocypher.c:2477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2477)

Source: [monocypher.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-208) · [LMX adapter: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26475) · [monocypher.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-211) · [LMX adapter: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:211 (monocypher: crypto_x25519_dirty_small)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-211) · [LMX adapter: crypto.lm2:26475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26475)


<a id="method-capi_9b94762901977381"></a>
## `crypto_x25519_inverse`

scalar "division" Used for OPRF. Be aware that exponential blinding is less secure than Diffie-Hellman key exchange.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `blind_salt` | `@[]uint8_t` | Destination for the curve point after scalar division by the private key. † |
| `private_key` | `const: @[]uint8_t` | Secret scalar whose multiplicative inverse is applied to the curve point. † |
| `curve_point` | `const: @[]uint8_t` | Encoded curve point to divide by the private scalar. † |

```c
void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_inverse`](../crypto.lm2#L26536):**

```lm2
crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
```

**C implementation:** [monocypher.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2822)

Source: [monocypher.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-201) · [LMX adapter: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26526) · [monocypher.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-204) · [LMX adapter: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:204 (monocypher: crypto_x25519_inverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-204) · [LMX adapter: crypto.lm2:26526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26526)


<a id="method-capi_ed05323c05397ef7"></a>
## `crypto_x25519_public_key`

Key exchange (X-25519) ----------------------

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `public_key` | `@[]uint8_t` | Destination for the 32-byte X25519 public key derived from the secret scalar. † |
| `secret_key` | `const: @[]uint8_t` | 32-byte secret scalar from which the public key is derived. † |

```c
void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_public_key`](../crypto.lm2#L26510):**

```lm2
crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
```

<details>
<summary>Details from the library documentation</summary>

Shared secrets are not quite random.
Hash them to derive an actual shared key.

</details>

**C implementation:** [monocypher.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1589)

Source: [monocypher.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-187) · [LMX adapter: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26503) · [monocypher.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-192) · [LMX adapter: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26503)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:192 (monocypher: crypto_x25519_public_key)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-192) · [LMX adapter: crypto.lm2:26503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26503)


<a id="method-capi_5ded4ce4c812af2e"></a>
## `crypto_x25519_to_eddsa`

Conversion to EdDSA

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `eddsa` | `@[]uint8_t` | Destination for the public key converted to the EdDSA curve representation. † |
| `x25519` | `const: @[]uint8_t` | Encoded X25519 public key to convert to EdDSA. † |

```c
void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )
```

**Native result:** `void`.

**Call shape [`crypto_x25519_to_eddsa`](../crypto.lm2#L26460):**

```lm2
crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
```

**C implementation:** [monocypher.c:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2389)

Source: [monocypher.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-198) · [LMX adapter: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453) · [monocypher.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-199) · [LMX adapter: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:199 (monocypher: crypto_x25519_to_eddsa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-199) · [LMX adapter: crypto.lm2:26453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453)
