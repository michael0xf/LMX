# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Secret data needs a controlled lifetime: allocation, access protection and clearing before release. Separate functions compare byte sequences and perform supporting operations on them.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-memory"></a>
## Memory and secret clearing

### Byte comparison and operations

Functions take an input length or define one in their contract; comparisons concern the supplied bytes.

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `x`, `y`, `b1_`, `b2_`, `buf1`, `buf2` | Two input ranges to compare. `sodium_add/sub` updates `a` in place and reads `b`; integers use little-endian byte order. |
| `n`, `nlen`, `size`, `len` | Byte lengths; for `calloc`, `n` is an element count and `size` the bytes per element. For `increment/is_zero`, `n` is the integer buffer and `nlen` its length. verify16/32/64 variants read exactly 16/32/64 bytes. |
| `secret`, `buf` | Mutable memory to wipe or pad; `memory_buffer_alloc_init` uses `buf` as allocator storage. `unpad` only reads the buffer. |
| `blocksize`, `max_buflen`, `unpadded_buflen`, `padded_buflen`, `padded_buflen_p`, `unpadded_buflen_p` | Block size and buffer capacity in bytes; `pad` takes the original length and outputs the padded length, while `unpad` takes the padded length and outputs the original length. |
| `alloc_count`, `free_count`, `cur_blocks`, `max_blocks`, `cur_used`, `max_used` | Output statistics: allocation/free and block counts, current/peak used bytes. |
| `verify`, `verbose` | `verify` selects allocator verification mode; `verbose` enables self-test result output. |

- [`crypto\crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L162)

  Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.

  **Result:** 1 if the buffers are equals, 0 otherwise.

  **Call shape [`apr_crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L162):**

  ```lm2
  crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_crypto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-219)

  Source: [apr_crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L199) · [apr_crypto.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d550a1a2d4518eb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L27034)

  **Call shape [`crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L27034):**

  ```lm2
  crypto\monocypher\crypto_verify16(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-160)

  Source: [monocypher.h:70](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4413cc7f1b85b981).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify16](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L70)

- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L27046)

  **Call shape [`crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L27046):**

  ```lm2
  crypto\monocypher\crypto_verify32(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-161)

  Source: [monocypher.h:71](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b5bd910ce5815e10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify32](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L71)

- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L27058)

  **Call shape [`crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L27058):**

  ```lm2
  crypto\monocypher\crypto_verify64(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-162)

  Source: [monocypher.h:72](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_ef1a6a609a38235d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_verify64](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L72)

- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2337)

  **Call shape [`crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2337):**

  ```lm2
  crypto\libsodium\crypto_verify_16(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [verify.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-88)

  Source: [crypto_verify_16.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b6c75ca8553a4d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8692)

  **Call shape [`crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8692):**

  ```lm2
  crypto\libsodium\crypto_verify_16_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [verify.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-10)

  Source: [crypto_verify_16.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_16.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ea70b7ae1d6ad8db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2343)

  **Call shape [`crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2343):**

  ```lm2
  crypto\libsodium\crypto_verify_32(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [verify.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-94)

  Source: [crypto_verify_32.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38bdeb86fed346cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8697)

  **Call shape [`crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8697):**

  ```lm2
  crypto\libsodium\crypto_verify_32_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [verify.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-16)

  Source: [crypto_verify_32.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_32.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4888334451b8e5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2349)

  **Call shape [`crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2349):**

  ```lm2
  crypto\libsodium\crypto_verify_64(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [verify.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-100)

  Source: [crypto_verify_64.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d563051360da473e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8702)

  **Call shape [`crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8702):**

  ```lm2
  crypto\libsodium\crypto_verify_64_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [verify.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-22)

  Source: [crypto_verify_64.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_verify_64.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_86e069041f382bba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L27201)

  **Call shape [`crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L27201):**

  ```lm2
  crypto\monocypher\crypto_wipe(input_secret input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-164)

  Source: [monocypher.h:77](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_77bf5443b313f4b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_wipe](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L77)

- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L25481)

  For size_t

  **Call shape [`mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L25481):**

  ```lm2
  crypto\mbedtls\mbedtls_calloc(input_n input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [platform.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-47)

  Source: [platform.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L146) · [platform.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e9845d51658014e).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L13138)

  Constant-time buffer comparison without branches.

  **Result:** Zero if the contents of the two buffers are the same,
  otherwise non-zero.

  **Call shape [`mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L13138):**

  ```lm2
  crypto\mbedtls\mbedtls_ct_memcmp(input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [constant_time.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fconstant_time.c&lang=en#line-67)

  Source: [constant_time.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/constant_time.h#L14) · [constant_time.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/constant_time.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e258986d53fd99d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L25444)

  Get the number of alloc/free so far.

  **Call shape [`mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L25444):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_count_get(input_alloc_count input_free_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-515)

  Source: [memory_buffer_alloc.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L82) · [memory_buffer_alloc.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e6dacaf3d584e9ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L25456)

  Get the current heap usage

  **Call shape [`mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L25456):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_cur_get(input_cur_used input_cur_blocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-533)

  Source: [memory_buffer_alloc.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L105) · [memory_buffer_alloc.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b47fc2545001bf3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L23002)

  Initialize use of stack-based memory allocator. The stack-based allocator does memory management inside the presented buffer and does not call calloc() and free(). It sets the global mbedtls_calloc() and mbedtls_free() pointers to its own functions. (Provided mbedtls_calloc() and mbedtls_free() are thread-safe if MBEDTLS_THREADING_C is defined)

  **Call shape [`mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L23002):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_init(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-566)

  Source: [memory_buffer_alloc.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L41) · [memory_buffer_alloc.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee1c8bf06e33265f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L25468)

  Get the peak heap usage so far

  **Call shape [`mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L25468):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_get(input_max_used input_max_blocks)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-521)

  Source: [memory_buffer_alloc.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L90) · [memory_buffer_alloc.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ea32c51993d6f71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23389)

  Reset peak statistics

  **Call shape [`mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23389):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_reset()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [memory_buffer_alloc.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-527)

  Source: [memory_buffer_alloc.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L100) · [memory_buffer_alloc.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0a6828289aab311).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11604)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11604):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-648)

  Source: [memory_buffer_alloc.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L130) · [memory_buffer_alloc.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2a1a37b5c874c7e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L23397)

  Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.

  **Call shape [`mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L23397):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_status()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [memory_buffer_alloc.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-496)

  Source: [memory_buffer_alloc.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L74) · [memory_buffer_alloc.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9084b3e60b9d35f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L23203)

  Verifies that all headers in the memory buffer are correct and contain sane values. Helps debug buffer-overflow errors.

  **Result:** 0 if verified, 1 otherwise

  **Call shape [`mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L23203):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_verify()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [memory_buffer_alloc.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-490)

  Source: [memory_buffer_alloc.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L116) · [memory_buffer_alloc.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9a2f27a3239667d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L11717)

  Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)

  **Call shape [`mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L11717):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_set_verify(input_verify)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memory_buffer_alloc.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-485)

  Source: [memory_buffer_alloc.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L63) · [memory_buffer_alloc.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_550053a55b6c1634).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L14321)

  Securely zeroize a buffer

  **Upstream usage excerpt:**

  ```c
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
      mbedtls_platform_zeroize(out, sizeof(out));

      return ret;
  }

  int main(void)
  {
      int ret;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L14321):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_zeroize(input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [platform_util.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=en#line-94)

  Source: [platform_util.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L137) · [platform_util.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform_util.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_079021f9df6cbfc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\add`](../../docs/core_catalog/bindings/crypto.lm2#L4357)

  **Call shape [`sodium_add`](../../docs/core_catalog/bindings/crypto.lm2#L4357):**

  ```lm2
  crypto\libsodium\add(input_a input_b input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-324)

  Source: [utils.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b343b2679054f5b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\compare`](../../docs/core_catalog/bindings/crypto.lm2#L3099)

  sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format. However, it is slower than sodium_memcmp().

  **Call shape [`sodium_compare`](../../docs/core_catalog/bindings/crypto.lm2#L3099):**

  ```lm2
  crypto\libsodium\compare(input_b1_ input_b2_ input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-229)

  Source: [utils.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L39) · [utils.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e3048d654678ee29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\increment`](../../docs/core_catalog/bindings/crypto.lm2#L4166)

  **Call shape [`sodium_increment`](../../docs/core_catalog/bindings/crypto.lm2#L4166):**

  ```lm2
  crypto\libsodium\increment(input_n input_nlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-277)

  Source: [utils.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e95343e13602e7d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L3082)

  **Call shape [`sodium_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L3082):**

  ```lm2
  crypto\libsodium\is_zero(input_n input_nlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-260)

  Source: [utils.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b7fa8c38651c23e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L3231)

  WARNING: sodium_memcmp() must be used to verify if two secret keys are equal, in constant time. It returns 0 if the keys are equal, and -1 if they differ. This function is not designed for lexicographical comparisons.

  **Call shape [`sodium_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L3231):**

  ```lm2
  crypto\libsodium\memcmp(input_b1_ input_b2_ input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-184)

  Source: [utils.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L29) · [utils.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e4ae2c1100fa775e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\pad`](../../docs/core_catalog/bindings/crypto.lm2#L4155)

  **Call shape [`sodium_pad`](../../docs/core_catalog/bindings/crypto.lm2#L4155):**

  ```lm2
  crypto\libsodium\pad(input_padded_buflen_p input_buf input_unpadded_buflen input_blocksize input_max_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-752)

  Source: [utils.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a453fb7e01628caa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\sub`](../../docs/core_catalog/bindings/crypto.lm2#L4364)

  **Call shape [`sodium_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4364):**

  ```lm2
  crypto\libsodium\sub(input_a input_b input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-373)

  Source: [utils.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8b308f12298b51f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\unpad`](../../docs/core_catalog/bindings/crypto.lm2#L4137)

  **Call shape [`sodium_unpad`](../../docs/core_catalog/bindings/crypto.lm2#L4137):**

  ```lm2
  crypto\libsodium\unpad(input_unpadded_buflen_p input_buf input_padded_buflen input_blocksize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-795)

  Source: [utils.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a251d085ed9225b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="example-capi_4413cc7f1b85b981"></a>
#### Call template: `crypto\crypto_verify16`

Compare two 16-byte values differing in one byte and check the mismatch result -1.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_uint8_t_array_16_parameter: a
        const_uint8_t_array_16_parameter: b
        return: int
        run:
            return: crypto\crypto_verify16(a b)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `a` | A readable 16-byte all-zero array. |
| `b` | A readable 16-byte array whose first byte is 1 and whose remaining bytes are zero. |

Conditions of this example:

- Both regions contain at least 16 readable bytes; no C-string terminator semantics apply.
- Both inputs are borrowed read-only; the comparison retains no pointer.

The check expects the native result: `-1`.

[LMX example](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L52) · [LMX test](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L66)

Test execution status: `NOT_RUN`.

### Clearing secrets

Clearing removes a value from the specified buffer before reuse or release.

`buffer`/`pnt` is the span to clear, and `size`/`len` is its byte length. Sodium_stackzero takes only the number of stack bytes to clear.

- [`crypto\crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L175)

  Always zero out the buffer provided, without being optimized out by the compiler.

  **Call shape [`apr_crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L175):**

  ```lm2
  crypto\apr_util\crypto_memzero(input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_crypto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-155)

  Source: [apr_crypto.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L190) · [apr_crypto.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_23fe10a3d3c364cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6927)

  LCOV_EXCL_STOP

  **Call shape [`sodium_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6927):**

  ```lm2
  crypto\libsodium\memzero(input_pnt input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-123)

  Source: [utils.c:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/utils.c#L120) · [utils.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_389c19e5a11ae6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2301)

  **Call shape [`sodium_stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2301):**

  ```lm2
  crypto\libsodium\stackzero(input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-157)

  Source: [utils.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d01efda56ef8ca4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Memory with access control

Operations allocate, lock and protect memory; release it after use of the data is complete.

| Arguments | Meaning and use |
| --- | --- |
| `ptr`, `addr`, `len` | Allocated block or protected-range address; `len` is the byte range for lock/unlock. `mprotect_*` changes access to a sodium-allocated block. |
| `size`, `count` | `malloc` takes bytes; `allocarray` takes `count` elements of `size` bytes each. |
| `calloc_func`, `free_func` | Paired zero-initializing allocation and release functions for Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L23761)

  **Call shape [`mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L23761):**

  ```lm2
  crypto\mbedtls\mbedtls_free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [platform.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-52)

  Source: [platform.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e1c4e7f30e3f3d0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L23383)

  Free the mutex for thread-safety and clear remaining memory

  **Call shape [`mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L23383):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_free()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [memory_buffer_alloc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-602)

  Source: [memory_buffer_alloc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L58) · [memory_buffer_alloc.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/memory_buffer_alloc.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac387f3c0e2ec5eb).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L13423)

  This function dynamically sets the memory-management functions used by the library, during runtime.

  **Result:** `0.`

  **Call shape [`mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L13423):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_calloc_free(input_calloc_func input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [platform.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-57)

  Source: [platform.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L151) · [platform.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/platform.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_249e120be9073bff).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L23403)

  Library deinitialization.

  **Upstream usage excerpt:**

  ```c

      /* Run the demo */
      PSA_CHECK(hmac_demo());

      /* Deinitialize the PSA crypto library. */
      mbedtls_psa_crypto_free();

  exit:
      return status == PSA_SUCCESS ? EXIT_SUCCESS : EXIT_FAILURE;
  }

  #endif
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L23403):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_crypto_free()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [psa_crypto.c:8403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8403)

  Source: [crypto_extra.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L232) · [crypto_extra.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fd9ac983416ebc3d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L23409)

  Free global mutexes.

  **Call shape [`mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L23409):**

  ```lm2
  crypto\mbedtls\mbedtls_threading_free_alt()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [threading.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=en#line-159)

  Source: [threading.c:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/threading.c#L156) · [threading.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/threading.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_093e2d69c5980e26).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L9045)

  **Call shape [`sodium_allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L9045):**

  ```lm2
  crypto\libsodium\allocarray(input_count input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-660)

  Source: [utils.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0bdc4cae31a5f6ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\free`](../../docs/core_catalog/bindings/crypto.lm2#L8820)

  **Call shape [`sodium_free`](../../docs/core_catalog/bindings/crypto.lm2#L8820):**

  ```lm2
  crypto\libsodium\free(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [utils.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-671) · [utils.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-677)

  Source: [utils.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9324cacd5eb5c486).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2311)

  WARNING: sodium_malloc() and sodium_allocarray() are not general-purpose allocation functions.

  **Call shape [`sodium_malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2311):**

  ```lm2
  crypto\libsodium\malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-647)

  Source: [utils.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L116) · [utils.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b457e144ef0bce0e).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6910)

  **Call shape [`sodium_mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6910):**

  ```lm2
  crypto\libsodium\mlock(input_addr input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-440)

  Source: [utils.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03697c8e597209c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8802)

  **Call shape [`sodium_mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8802):**

  ```lm2
  crypto\libsodium\mprotect_noaccess(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-734)

  Source: [utils.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_69ee2d858cbb870a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8807)

  **Call shape [`sodium_mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8807):**

  ```lm2
  crypto\libsodium\mprotect_readonly(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-740)

  Source: [utils.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_73035ab3af21ae9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8812)

  **Call shape [`sodium_mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8812):**

  ```lm2
  crypto\libsodium\mprotect_readwrite(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-746)

  Source: [utils.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d0bbf7e9dc7fcec4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6916)

  **Call shape [`sodium_munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6916):**

  ```lm2
  crypto\libsodium\munlock(input_addr input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [utils.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-456)

  Source: [utils.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_014c5d752a960059).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
