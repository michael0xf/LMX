# Memory and secret clearing

Memory and secret clearing — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Secret data needs a controlled lifetime: allocation, access protection and clearing before release. Separate functions compare byte sequences and perform supporting operations on them.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L165)

  Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.

  **Result:** 1 if the buffers are equals, 0 otherwise.

  **Call shape [`apr_crypto_equals`](../../docs/core_catalog/bindings/crypto.lm2#L165):**

  ```lm2
  crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
  ```

  **C implementation:** [apr_crypto.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-219)

  Source: [apr_crypto.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-199) · [LMX adapter: crypto.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-154) · [apr_crypto.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-208) · [LMX adapter: crypto.lm2:154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-154)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d550a1a2d4518eb2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L26174)

  **Call shape [`crypto_verify16`](../../docs/core_catalog/bindings/crypto.lm2#L26174):**

  ```lm2
  crypto\monocypher\crypto_verify16(input_a input_b)
  ```

  **C implementation:** [monocypher.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-160)

  Source: [monocypher.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-70) · [LMX adapter: crypto.lm2:26168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26168)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4413cc7f1b85b981).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:70 (monocypher: crypto_verify16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-70) · [LMX adapter: crypto.lm2:26168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26168)

- [`crypto\crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L26185)

  **Call shape [`crypto_verify32`](../../docs/core_catalog/bindings/crypto.lm2#L26185):**

  ```lm2
  crypto\monocypher\crypto_verify32(input_a input_b)
  ```

  **C implementation:** [monocypher.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-161)

  Source: [monocypher.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-71) · [LMX adapter: crypto.lm2:26179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26179)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b5bd910ce5815e10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:71 (monocypher: crypto_verify32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-71) · [LMX adapter: crypto.lm2:26179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26179)

- [`crypto\crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L26196)

  **Call shape [`crypto_verify64`](../../docs/core_catalog/bindings/crypto.lm2#L26196):**

  ```lm2
  crypto\monocypher\crypto_verify64(input_a input_b)
  ```

  **C implementation:** [monocypher.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-162)

  Source: [monocypher.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-72) · [LMX adapter: crypto.lm2:26190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26190)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_ef1a6a609a38235d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:72 (monocypher: crypto_verify64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-72) · [LMX adapter: crypto.lm2:26190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26190)

- [`crypto\crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2273)

  **Call shape [`crypto_verify_16`](../../docs/core_catalog/bindings/crypto.lm2#L2273):**

  ```lm2
  crypto\libsodium\crypto_verify_16(input_x input_y)
  ```

  **C implementation:** [verify.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-88)

  Source: [crypto_verify_16.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_16.h&lang=en#line-16) · [LMX adapter: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b6c75ca8553a4d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356)

  **Call shape [`crypto_verify_16_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356):**

  ```lm2
  crypto\libsodium\crypto_verify_16_bytes()
  ```

  **C implementation:** [verify.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-10)

  Source: [crypto_verify_16.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_16.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ea70b7ae1d6ad8db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2279)

  **Call shape [`crypto_verify_32`](../../docs/core_catalog/bindings/crypto.lm2#L2279):**

  ```lm2
  crypto\libsodium\crypto_verify_32(input_x input_y)
  ```

  **C implementation:** [verify.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-94)

  Source: [crypto_verify_32.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_32.h&lang=en#line-16) · [LMX adapter: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38bdeb86fed346cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361)

  **Call shape [`crypto_verify_32_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361):**

  ```lm2
  crypto\libsodium\crypto_verify_32_bytes()
  ```

  **C implementation:** [verify.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-16)

  Source: [crypto_verify_32.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_32.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4888334451b8e5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2285)

  **Call shape [`crypto_verify_64`](../../docs/core_catalog/bindings/crypto.lm2#L2285):**

  ```lm2
  crypto\libsodium\crypto_verify_64(input_x input_y)
  ```

  **C implementation:** [verify.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-100)

  Source: [crypto_verify_64.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_64.h&lang=en#line-16) · [LMX adapter: crypto.lm2:2267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d563051360da473e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366)

  **Call shape [`crypto_verify_64_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366):**

  ```lm2
  crypto\libsodium\crypto_verify_64_bytes()
  ```

  **C implementation:** [verify.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_verify%2Fverify.c&lang=en#line-22)

  Source: [crypto_verify_64.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_verify_64.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_86e069041f382bba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L26352)

  **Call shape [`crypto_wipe`](../../docs/core_catalog/bindings/crypto.lm2#L26352):**

  ```lm2
  crypto\monocypher\crypto_wipe(input_secret input_size)
  ```

  **C implementation:** [monocypher.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-164)

  Source: [monocypher.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-77) · [LMX adapter: crypto.lm2:26346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26346)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_77bf5443b313f4b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:77 (monocypher: crypto_wipe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-77) · [LMX adapter: crypto.lm2:26346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26346)

- [`crypto\mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L24564)

  For size_t

  **Call shape [`mbedtls_calloc`](../../docs/core_catalog/bindings/crypto.lm2#L24564):**

  ```lm2
  crypto\mbedtls\mbedtls_calloc(input_n input_size)
  ```

  **C implementation:** [platform.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-47)

  Source: [platform.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-146) · [LMX adapter: crypto.lm2:24557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24557) · [platform.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-148) · [LMX adapter: crypto.lm2:24557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e9845d51658014e).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L12177)

  Constant-time buffer comparison without branches.

  **Result:** Zero if the contents of the two buffers are the same,
  otherwise non-zero.

  **Call shape [`mbedtls_ct_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L12177):**

  ```lm2
  crypto\mbedtls\mbedtls_ct_memcmp(input_a input_b input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is equivalent to the standard memcmp function, but is likely to be
  compiled to code using bitwise operations rather than a branch, such that
  the time taken is constant w.r.t. the data pointed to by `a` and `b`,
  and w.r.t. whether `a` and `b` are equal or not. It is not constant-time
  w.r.t. `n` .

  This function can be used to write constant-time code by replacing branches
  with bit operations using masks.

  </details>

  **C implementation:** [constant_time.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fconstant_time.c&lang=en#line-67)

  Source: [constant_time.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fconstant_time.h&lang=en#line-14) · [LMX adapter: crypto.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12167) · [constant_time.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fconstant_time.h&lang=en#line-32) · [LMX adapter: crypto.lm2:12167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e258986d53fd99d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L24530)

  Get the number of alloc/free so far.

  **Call shape [`mbedtls_memory_buffer_alloc_count_get`](../../docs/core_catalog/bindings/crypto.lm2#L24530):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_count_get(input_alloc_count input_free_count)
  ```

  **C implementation:** [memory_buffer_alloc.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-515)

  Source: [memory_buffer_alloc.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-82) · [LMX adapter: crypto.lm2:24524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24524) · [memory_buffer_alloc.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-88) · [LMX adapter: crypto.lm2:24524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24524)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e6dacaf3d584e9ae).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L24541)

  Get the current heap usage

  **Call shape [`mbedtls_memory_buffer_alloc_cur_get`](../../docs/core_catalog/bindings/crypto.lm2#L24541):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_cur_get(input_cur_used input_cur_blocks)
  ```

  **C implementation:** [memory_buffer_alloc.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-533)

  Source: [memory_buffer_alloc.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-105) · [LMX adapter: crypto.lm2:24534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24534) · [memory_buffer_alloc.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-113) · [LMX adapter: crypto.lm2:24534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b47fc2545001bf3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L21988)

  Initialize use of stack-based memory allocator. The stack-based allocator does memory management inside the presented buffer and does not call calloc() and free(). It sets the global mbedtls_calloc() and mbedtls_free() pointers to its own functions. (Provided mbedtls_calloc() and mbedtls_free() are thread-safe if MBEDTLS_THREADING_C is defined)

  **Call shape [`mbedtls_memory_buffer_alloc_init`](../../docs/core_catalog/bindings/crypto.lm2#L21988):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_init(input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This code is not optimized and provides a straight-forward
  implementation of a stack-based memory allocator.

  </details>

  **C implementation:** [memory_buffer_alloc.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-566)

  Source: [memory_buffer_alloc.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-41) · [LMX adapter: crypto.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21978) · [memory_buffer_alloc.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-56) · [LMX adapter: crypto.lm2:21978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee1c8bf06e33265f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L24552)

  Get the peak heap usage so far

  **Call shape [`mbedtls_memory_buffer_alloc_max_get`](../../docs/core_catalog/bindings/crypto.lm2#L24552):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_get(input_max_used input_max_blocks)
  ```

  **C implementation:** [memory_buffer_alloc.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-521)

  Source: [memory_buffer_alloc.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-90) · [LMX adapter: crypto.lm2:24545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24545) · [memory_buffer_alloc.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-98) · [LMX adapter: crypto.lm2:24545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ea32c51993d6f71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L22374)

  Reset peak statistics

  **Call shape [`mbedtls_memory_buffer_alloc_max_reset`](../../docs/core_catalog/bindings/crypto.lm2#L22374):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_max_reset()
  ```

  **C implementation:** [memory_buffer_alloc.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-527)

  Source: [memory_buffer_alloc.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-100) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363) · [memory_buffer_alloc.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-103) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0a6828289aab311).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10368)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_memory_buffer_alloc_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10368):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_self_test(input_verbose)
  ```

  <a id="worked-capi_d2a1a37b5c874c7e"></a>
  **LMX example · `mbedtls_memory_buffer_alloc_self_test`**

  Run the MEMORY_BUFFER_ALLOC self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_memory_buffer_alloc_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [memory_buffer_alloc.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-648)

  Source: [memory_buffer_alloc.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-130) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263) · [memory_buffer_alloc.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-135) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2a1a37b5c874c7e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L22382)

  Print out the status of the allocated memory (primarily for use after a program should have de-allocated all memory) Prints out a list of 'still allocated' blocks and their stack trace if MBEDTLS_MEMORY_BACKTRACE is defined.

  **Call shape [`mbedtls_memory_buffer_alloc_status`](../../docs/core_catalog/bindings/crypto.lm2#L22382):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_status()
  ```

  **C implementation:** [memory_buffer_alloc.c:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-496)

  Source: [memory_buffer_alloc.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-74) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363) · [memory_buffer_alloc.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-80) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9084b3e60b9d35f2).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L22188)

  Verifies that all headers in the memory buffer are correct and contain sane values. Helps debug buffer-overflow errors.

  **Result:** 0 if verified, 1 otherwise

  **Call shape [`mbedtls_memory_buffer_alloc_verify`](../../docs/core_catalog/bindings/crypto.lm2#L22188):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_verify()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Prints out first failure if MBEDTLS_MEMORY_DEBUG is defined.
  Prints out full header information if MBEDTLS_MEMORY_DEBUG
  is defined. (Includes stack trace information for each block if
  MBEDTLS_MEMORY_BACKTRACE is defined as well).

  </details>

  **C implementation:** [memory_buffer_alloc.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-490)

  Source: [memory_buffer_alloc.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-116) · [LMX adapter: crypto.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22173) · [memory_buffer_alloc.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-127) · [LMX adapter: crypto.lm2:22173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9a2f27a3239667d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10481)

  Determine when the allocator should automatically verify the state of the entire chain of headers / meta-data. (Default: MBEDTLS_MEMORY_VERIFY_NONE)

  **Call shape [`mbedtls_memory_buffer_set_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10481):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_set_verify(input_verify)
  ```

  **C implementation:** [memory_buffer_alloc.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-485)

  Source: [memory_buffer_alloc.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-63) · [LMX adapter: crypto.lm2:10474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10474) · [memory_buffer_alloc.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-71) · [LMX adapter: crypto.lm2:10474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_550053a55b6c1634).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L13360)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_platform_zeroize`](../../docs/core_catalog/bindings/crypto.lm2#L13360):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_zeroize(input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function is meant to wipe the data contained in a buffer so
  that it can no longer be recovered even if the program memory
  is later compromised. Call this function on sensitive data
  stored on the stack before returning from a function, and on
  sensitive data stored on the heap before freeing the heap
  object.

  It is extremely difficult to guarantee that calls to
  mbedtls_platform_zeroize() are not removed by aggressive
  compiler optimizations in a portable way. For this reason, Mbed
  TLS provides the configuration option
  MBEDTLS_PLATFORM_ZEROIZE_ALT, which allows users to configure
  mbedtls_platform_zeroize() to use a suitable implementation for
  their platform and needs

  </details>

  **C implementation:** [platform_util.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform_util.c&lang=en#line-94)

  Source: [platform_util.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=en#line-137) · [LMX adapter: crypto.lm2:13353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13353) · [platform_util.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform_util.h&lang=en#line-159) · [LMX adapter: crypto.lm2:13353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_079021f9df6cbfc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\add`](../../docs/core_catalog/bindings/crypto.lm2#L4036)

  **Call shape [`sodium_add`](../../docs/core_catalog/bindings/crypto.lm2#L4036):**

  ```lm2
  crypto\libsodium\add(input_a input_b input_len)
  ```

  **C implementation:** [utils.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-324)

  Source: [utils.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-56) · [LMX adapter: crypto.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b343b2679054f5b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\compare`](../../docs/core_catalog/bindings/crypto.lm2#L2787)

  sodium_compare() returns -1 if b1_ < b2_, 1 if b1_ > b2_ and 0 if b1_ == b2_ It is suitable for lexicographical comparisons, or to compare nonces and counters stored in little-endian format. However, it is slower than sodium_memcmp().

  **Call shape [`sodium_compare`](../../docs/core_catalog/bindings/crypto.lm2#L2787):**

  ```lm2
  crypto\libsodium\compare(input_b1_ input_b2_ input_len)
  ```

  **C implementation:** [utils.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-229)

  Source: [utils.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-39) · [LMX adapter: crypto.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2776) · [utils.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-46) · [LMX adapter: crypto.lm2:2776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2776)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e3048d654678ee29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\increment`](../../docs/core_catalog/bindings/crypto.lm2#L3845)

  **Call shape [`sodium_increment`](../../docs/core_catalog/bindings/crypto.lm2#L3845):**

  ```lm2
  crypto\libsodium\increment(input_n input_nlen)
  ```

  **C implementation:** [utils.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-277)

  Source: [utils.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-53) · [LMX adapter: crypto.lm2:3839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e95343e13602e7d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L2771)

  **Call shape [`sodium_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L2771):**

  ```lm2
  crypto\libsodium\is_zero(input_n input_nlen)
  ```

  **C implementation:** [utils.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-260)

  Source: [utils.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-50) · [LMX adapter: crypto.lm2:2764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2764)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b7fa8c38651c23e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L2915)

  WARNING: sodium_memcmp() must be used to verify if two secret keys are equal, in constant time. It returns 0 if the keys are equal, and -1 if they differ. This function is not designed for lexicographical comparisons.

  **Call shape [`sodium_memcmp`](../../docs/core_catalog/bindings/crypto.lm2#L2915):**

  ```lm2
  crypto\libsodium\memcmp(input_b1_ input_b2_ input_len)
  ```

  **C implementation:** [utils.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-184)

  Source: [utils.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-29) · [LMX adapter: crypto.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2905) · [utils.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-36) · [LMX adapter: crypto.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e4ae2c1100fa775e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\pad`](../../docs/core_catalog/bindings/crypto.lm2#L3834)

  **Call shape [`sodium_pad`](../../docs/core_catalog/bindings/crypto.lm2#L3834):**

  ```lm2
  crypto\libsodium\pad(input_padded_buflen_p input_buf input_unpadded_buflen input_blocksize input_max_buflen)
  ```

  **C implementation:** [utils.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-752)

  Source: [utils.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-169) · [LMX adapter: crypto.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a453fb7e01628caa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\sub`](../../docs/core_catalog/bindings/crypto.lm2#L4043)

  **Call shape [`sodium_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4043):**

  ```lm2
  crypto\libsodium\sub(input_a input_b input_len)
  ```

  **C implementation:** [utils.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-373)

  Source: [utils.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-59) · [LMX adapter: crypto.lm2:4028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8b308f12298b51f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\unpad`](../../docs/core_catalog/bindings/crypto.lm2#L3818)

  **Call shape [`sodium_unpad`](../../docs/core_catalog/bindings/crypto.lm2#L3818):**

  ```lm2
  crypto\libsodium\unpad(input_unpadded_buflen_p input_buf input_padded_buflen input_blocksize)
  ```

  **C implementation:** [utils.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-795)

  Source: [utils.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-173) · [LMX adapter: crypto.lm2:3808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3808)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a251d085ed9225b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="example-capi_4413cc7f1b85b981"></a>
#### LMX example · `crypto_verify16`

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

[`crypto_verify16`](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4413cc7f1b85b981) · [Reference inputs](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L58) · [Call check](../../docs/core_catalog/bindings/systems_monocypher.help.lm2#L72)

**Practical examples**

- [Authenticate ciphertext and its cleartext header](../../docs/core_catalog/bindings/help/systems_monocypher.md#scenario-monocypher-authenticated-message)
- [Check BLAKE2b against a known vector and chunked input](../../docs/core_catalog/bindings/help/systems_monocypher.md#scenario-monocypher-blake2b-stream)
- [Derive the same shared secret at both peers](../../docs/core_catalog/bindings/help/systems_monocypher.md#scenario-monocypher-shared-secret)
- [Verify a signature and detect a changed message](../../docs/core_catalog/bindings/help/systems_monocypher.md#scenario-monocypher-signed-message)

### Clearing secrets

Clearing removes a value from the specified buffer before reuse or release.

`buffer`/`pnt` is the span to clear, and `size`/`len` is its byte length. Sodium_stackzero takes only the number of stack bytes to clear.

- [`crypto\crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L178)

  Always zero out the buffer provided, without being optimized out by the compiler.

  **Call shape [`apr_crypto_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L178):**

  ```lm2
  crypto\apr_util\crypto_memzero(input_buffer input_size)
  ```

  **C implementation:** [apr_crypto.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-155)

  Source: [apr_crypto.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-190) · [LMX adapter: crypto.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-170) · [apr_crypto.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-197) · [LMX adapter: crypto.lm2:170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_23fe10a3d3c364cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6591)

  LCOV_EXCL_STOP

  **Call shape [`sodium_memzero`](../../docs/core_catalog/bindings/crypto.lm2#L6591):**

  ```lm2
  crypto\libsodium\memzero(input_pnt input_len)
  ```

  <a id="worked-capi_389c19e5a11ae6ca"></a>
  **LMX example · `sodium_memzero`**

  Count calls to `memzero` while processing the next item.

  ```lm2
  if: hasItem
      crypto\libsodium\memzero(pnt len)
      calls += 1
  ```

  Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

  **C implementation:** [utils.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-123)

  Source: [utils.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-120) · [utils.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6584)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_389c19e5a11ae6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2238)

  **Call shape [`sodium_stackzero`](../../docs/core_catalog/bindings/crypto.lm2#L2238):**

  ```lm2
  crypto\libsodium\stackzero(input_len)
  ```

  **C implementation:** [utils.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-157)

  Source: [utils.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-27) · [LMX adapter: crypto.lm2:2234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d01efda56ef8ca4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Memory with access control

Operations allocate, lock and protect memory; release it after use of the data is complete.

| Arguments | Meaning and use |
| --- | --- |
| `ptr`, `addr`, `len` | Allocated block or protected-range address; `len` is the byte range for lock/unlock. `mprotect_*` changes access to a sodium-allocated block. |
| `size`, `count` | `malloc` takes bytes; `allocarray` takes `count` elements of `size` bytes each. |
| `calloc_func`, `free_func` | Paired zero-initializing allocation and release functions for Mbed TLS. |

- [`crypto\mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L22848)

  **Call shape [`mbedtls_free`](../../docs/core_catalog/bindings/crypto.lm2#L22848):**

  ```lm2
  crypto\mbedtls\mbedtls_free(input_ptr)
  ```

  **C implementation:** [platform.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-52)

  Source: [platform.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-149) · [LMX adapter: crypto.lm2:22844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22844)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e1c4e7f30e3f3d0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L22368)

  Free the mutex for thread-safety and clear remaining memory

  **Call shape [`mbedtls_memory_buffer_alloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L22368):**

  ```lm2
  crypto\mbedtls\mbedtls_memory_buffer_alloc_free()
  ```

  **C implementation:** [memory_buffer_alloc.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmemory_buffer_alloc.c&lang=en#line-602)

  Source: [memory_buffer_alloc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-58) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363) · [memory_buffer_alloc.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmemory_buffer_alloc.h&lang=en#line-61) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac387f3c0e2ec5eb).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L12461)

  This function dynamically sets the memory-management functions used by the library, during runtime.

  **Result:** `0.`

  **Call shape [`mbedtls_platform_set_calloc_free`](../../docs/core_catalog/bindings/crypto.lm2#L12461):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_set_calloc_free(input_calloc_func input_free_func)
  ```

  <a id="worked-capi_249e120be9073bff"></a>
  **LMX example · `mbedtls_platform_set_calloc_free`**

  Compare the result of `mbedtls_platform_set_calloc_free` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_platform_set_calloc_free(calloc_func free_func)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [platform.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fplatform.c&lang=en#line-57)

  Source: [platform.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-151) · [LMX adapter: crypto.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12452) · [platform.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fplatform.h&lang=en#line-160) · [LMX adapter: crypto.lm2:12452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12452)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_249e120be9073bff).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L22388)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_psa_crypto_free`](../../docs/core_catalog/bindings/crypto.lm2#L22388):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_crypto_free()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function clears all data associated with the PSA layer,
  including the whole key store.
  This function is not thread safe, it wipes every key slot regardless of
  state and reader count. It should only be called when no slot is in use.

  This is an Mbed TLS extension.

  </details>

  **C implementation:** [psa_crypto.c:8403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8403)

  Source: [crypto_extra.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-232) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363) · [crypto_extra.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-242) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fd9ac983416ebc3d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L22394)

  Free global mutexes.

  **Call shape [`mbedtls_threading_free_alt`](../../docs/core_catalog/bindings/crypto.lm2#L22394):**

  ```lm2
  crypto\mbedtls\mbedtls_threading_free_alt()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free global mutexes

  </details>

  **C implementation:** [threading.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=en#line-159)

  Source: [threading.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fthreading.c&lang=en#line-156) · [threading.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fthreading.h&lang=en#line-99) · [LMX adapter: crypto.lm2:22363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_093e2d69c5980e26).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L8707)

  **Call shape [`sodium_allocarray`](../../docs/core_catalog/bindings/crypto.lm2#L8707):**

  ```lm2
  crypto\libsodium\allocarray(input_count input_size)
  ```

  **C implementation:** [utils.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-660)

  Source: [utils.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-154) · [LMX adapter: crypto.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0bdc4cae31a5f6ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\free`](../../docs/core_catalog/bindings/crypto.lm2#L8484)

  **Call shape [`sodium_free`](../../docs/core_catalog/bindings/crypto.lm2#L8484):**

  ```lm2
  crypto\libsodium\free(input_ptr)
  ```

  **C implementation — source variants:** [utils.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-671) · [utils.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-677)

  Source: [utils.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-157) · [LMX adapter: crypto.lm2:8480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8480)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9324cacd5eb5c486).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2248)

  WARNING: sodium_malloc() and sodium_allocarray() are not general-purpose allocation functions.

  **Call shape [`sodium_malloc`](../../docs/core_catalog/bindings/crypto.lm2#L2248):**

  ```lm2
  crypto\libsodium\malloc(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  They return a pointer to a region filled with 0xd0 bytes, immediately
  followed by a guard page. As a result, accessing a single byte after the
  requested allocation size will intentionally trigger a segmentation fault.

  A canary and an additional guard page placed before the beginning of the
  region may also kill the process if a buffer underflow is detected.

  The memory layout is:
  [unprotected region size (read only)][guard page (no access)][unprotected pages
  (read/write)][guard page (no access)]

  The layout of the unprotected pages is:
  [optional padding][16-bytes canary][user region]

  Important limitations:
  - These functions are significantly slower than standard allocation functions.
  - Each allocation requires 3 or 4 additional pages.
  - The returned address will not be aligned if the allocation size is not
  a multiple of the required alignment. For this reason, these functions
  are designed to store data such as secret keys and messages.

  sodium_malloc() can be used to allocate any libsodium data structure.

  The crypto_generichash_state structure is packed and its length is
  either 357 or 361 bytes. When using sodium_malloc() to allocate a
  crypto_generichash_state structure, padding must be added to ensure
  proper alignment. Use crypto_generichash_statebytes() rather than sizeof():

  state = sodium_malloc(crypto_generichash_statebytes());

  </details>

  **C implementation:** [utils.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-647)

  Source: [utils.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-116) · [LMX adapter: crypto.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2242) · [utils.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-151) · [LMX adapter: crypto.lm2:2242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b457e144ef0bce0e).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6574)

  **Call shape [`sodium_mlock`](../../docs/core_catalog/bindings/crypto.lm2#L6574):**

  ```lm2
  crypto\libsodium\mlock(input_addr input_len)
  ```

  **C implementation:** [utils.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-440)

  Source: [utils.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-111) · [LMX adapter: crypto.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03697c8e597209c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8466)

  **Call shape [`sodium_mprotect_noaccess`](../../docs/core_catalog/bindings/crypto.lm2#L8466):**

  ```lm2
  crypto\libsodium\mprotect_noaccess(input_ptr)
  ```

  **C implementation:** [utils.c:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-734)

  Source: [utils.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-160) · [LMX adapter: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_69ee2d858cbb870a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8471)

  **Call shape [`sodium_mprotect_readonly`](../../docs/core_catalog/bindings/crypto.lm2#L8471):**

  ```lm2
  crypto\libsodium\mprotect_readonly(input_ptr)
  ```

  **C implementation:** [utils.c:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-740)

  Source: [utils.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-163) · [LMX adapter: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_73035ab3af21ae9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8476)

  **Call shape [`sodium_mprotect_readwrite`](../../docs/core_catalog/bindings/crypto.lm2#L8476):**

  ```lm2
  crypto\libsodium\mprotect_readwrite(input_ptr)
  ```

  **C implementation:** [utils.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-746)

  Source: [utils.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-166) · [LMX adapter: crypto.lm2:8461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d0bbf7e9dc7fcec4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6580)

  **Call shape [`sodium_munlock`](../../docs/core_catalog/bindings/crypto.lm2#L6580):**

  ```lm2
  crypto\libsodium\munlock(input_addr input_len)
  ```

  **C implementation:** [utils.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Futils.c&lang=en#line-456)

  Source: [utils.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-114) · [LMX adapter: crypto.lm2:6567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_014c5d752a960059).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
