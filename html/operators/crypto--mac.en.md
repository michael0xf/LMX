# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A MAC is a message authentication code computed with a secret key. One side computes it and the other verifies it for the same data. Large messages use init, update and final; verify checks an existing code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-mac"></a>
## Message authentication

### Shared MAC context

The context retains the algorithm and key between successive message chunks.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `cipher_info`, `alg` | Context/operation holds a MAC computation; cipher_info or PSA alg selects the scheme. |
| `k`, `key`, `key_len`, `keylen`, `keybits` | The key supplies the MAC secret; byte lengths describe a raw key, and keybits counts bits. In PSA, key is a key ID. |
| `in`, `inlen`, `input`, `in_len`, `ilen`, `input_length` | Input message bytes and length; update adds the next chunk. |
| `out`, `h`, `output`, `output_len`, `mac`, `mac_size`, `mac_length` | Compute/final writes a MAC; verify reads an expected MAC. Mac_size is capacity, and mac_length is actual or expected length according to the call form. |
| `iv`, `iv_len`, `ad`, `ad_len`, `olen`, `tag_len` | Cipher_auth encrypt/decrypt takes an IV and additional data; output receives transformed bytes with a tag of the selected length. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4769)

  **Call shape [`crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4769):**

  ```lm2
  crypto\libsodium\crypto_auth(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-24)

  Source: [crypto_auth.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L29) · [crypto_auth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c0ba52ce84984f2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7287)

  **Call shape [`crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7287):**

  ```lm2
  crypto\libsodium\crypto_auth_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_auth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-6)

  Source: [crypto_auth.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e022e0ce201d66).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7337)

  **Call shape [`crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7337):**

  ```lm2
  crypto\libsodium\crypto_auth_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_auth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-12)

  Source: [crypto_auth.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f957b926af37c02a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9206)

  **Call shape [`crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9206):**

  ```lm2
  crypto\libsodium\crypto_auth_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_auth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-38)

  Source: [crypto_auth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L39) · [crypto_auth.c:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e85cab647dfbc680).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6999)

  **Call shape [`crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6999):**

  ```lm2
  crypto\libsodium\crypto_auth_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_auth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-18)

  Source: [crypto_auth.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bb59685766adba9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3146)

  **Call shape [`crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3146):**

  ```lm2
  crypto\libsodium\crypto_auth_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-31)

  Source: [crypto_auth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L34) · [crypto_auth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/crypto_auth.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f6a07b9818f271c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L13002)

  This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L13002):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_cmac_prf_128(input_key input_key_len input_input input_in_len input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-387)

  Source: [cmac.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cmac.c#L384) · [cmac.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L203)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ac0e16b86dc86be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17094)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_AUTH_FAILED if data is not authentic.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17094):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_decrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cipher.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1665)

  Source: [cipher.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1662) · [cipher.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b2f92cea7a075354).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17122)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17122):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_encrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cipher.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1614)

  Source: [cipher.c:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1611) · [cipher.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2568bde1fa3abe31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L14630)

  This function calculates the full generic CMAC on the input buffer with the provided key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L14630):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac(input_cipher_info input_key input_keylen input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-347)

  Source: [cmac.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L170) · [cmac.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d2e7a726cbf5b01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17247)

  This function finishes an ongoing CMAC operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17247):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-268)

  Source: [cmac.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L133) · [cmac.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c189ed6174dc8454).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24574)

  This function starts a new CMAC operation with the same key as the previous one.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24574):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_reset(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-327)

  Source: [cmac.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L152) · [cmac.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f06f5bab4ac9b320).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L17034)

  This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data. It must be called with an initialized cipher context.

  **Result:** `0` on success.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L17034):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_starts(input_ctx input_key input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-156)

  Source: [cmac.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L75) · [cmac.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9eb517507d8b4c2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16998)

  This function feeds an input buffer into an ongoing CMAC computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16998):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-198)

  Source: [cmac.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L108) · [cmac.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_527e85bc2a9c7fe6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11548)

  The CMAC checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11548):**

  ```lm2
  crypto\mbedtls\mbedtls_cmac_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [cmac.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-915)

  Source: [cmac.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L226) · [cmac.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf99d7e45cabf378).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25357)

  Abort a MAC operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
      PSA_CHECK(psa_mac_update(&op, msg2_part2, sizeof(msg2_part2)));
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25357):**

  ```lm2
  crypto\mbedtls\psa_mac_abort(input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2626)

  Source: [crypto.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1561) · [crypto.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1586)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f82cf22b2ca924a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13772)

  Calculate the MAC (message authentication code) of a message.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13772):**

  ```lm2
  crypto\mbedtls\psa_mac_compute(input_key input_alg input_input input_input_length input_mac input_mac_size input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2958)

  Source: [crypto.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1184) · [crypto.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d47e92e105ed2d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23267)

  Return an initial value for a MAC operation object.

  **Call shape [`psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23267):**

  ```lm2
  crypto\mbedtls\psa_mac_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [crypto_struct.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-153)

  Source: [crypto.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1311) · [crypto.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36314240f19bb551).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L21953)

  Add a message fragment to a multipart MAC operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  size_t out_len = 0;

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg1_part1, sizeof(msg1_part1)));
  PSA_CHECK(psa_mac_update(&op, msg1_part2, sizeof(msg1_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  print_buf("msg1", out, out_len);

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg2_part1, sizeof(msg2_part1)));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L21953):**

  ```lm2
  crypto\mbedtls\psa_mac_update(input_operation input_input input_input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2771)

  Source: [crypto.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1439) · [crypto.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1593997f40b2bd65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13675)

  Calculate the MAC of a message and compare it with a reference value.

  **Result:** #PSA_SUCCESS
  The expected MAC is identical to the actual MAC of the input.
  #PSA_ERROR_INVALID_SIGNATURE
  The MAC of the message was calculated successfully, but it
  differs from the expected value.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13675):**

  ```lm2
  crypto\mbedtls\psa_mac_verify(input_key input_alg input_input input_input_length input_mac input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2985)

  Source: [crypto.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1234) · [crypto.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c03a37f58005a0d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21974)

  Finish the calculation of the MAC of a message and compare it with an expected value.

  **Result:** #PSA_SUCCESS
  The expected MAC is identical to the actual MAC of the message.
  #PSA_ERROR_INVALID_SIGNATURE
  The MAC of the message was calculated successfully, but it
  differs from the expected MAC.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active mac verify
  operation), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21974):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_finish(input_operation input_mac input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2864)

  Source: [crypto.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1519) · [crypto.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_20e39c52d33234c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22017)

  Set up a multipart MAC verification operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22017):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_setup(input_operation input_key input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2764)

  Source: [crypto.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1377) · [crypto.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1435)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b0252a0d38180575).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### HMAC

HMAC combines a key with a selected hash function and supports one-shot or streaming computation.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `ctx`, `md_info` | HMAC state persists through init/starts, update and final/finish; md_info selects the hash. HMAC-DRBG uses a distinct ctx type for generation. |
| `k`, `key`, `keylen`, `in`, `inlen`, `input`, `ilen` | HMAC takes a key and message bytes with lengths; keygen fills a key. |
| `out`, `h`, `output`, `out_len`, `output_len` | HMAC final writes a MAC, while verify reads h. DRBG random writes the requested random-byte count to output. |
| `f_entropy`, `p_entropy`, `p_rng`, `additional`, `add_len`, `custom`, `len`, `data`, `data_len` | DRBG takes an entropy callback with state, optional additional input and personalization/seed buffers. |
| `resistance`, `interval`, `path`, `verbose` | Prediction resistance selects reseeding before generation; interval counts requests until reseed. Path selects a seed file, and verbose selects self-test output. |
| `oid`, `md_hmac` | `oid` is the input ASN.1 HMAC OID; `md_hmac` receives the corresponding hash-algorithm identifier. |

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4779)

  **Call shape [`crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4779):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-101)

  Source: [crypto_auth_hmacsha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L24) · [auth_hmacsha256.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_15608a5ff450979b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7292)

  **Call shape [`crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7292):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb479689fe7f751f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3316)

  **Call shape [`crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3316):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-86)

  Source: [crypto_auth_hmacsha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L58) · [auth_hmacsha256.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eefc3d4e6e8e138).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3288)

  **Call shape [`crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3288):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_init(input_state input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-38)

  Source: [crypto_auth_hmacsha256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L47) · [auth_hmacsha256.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c57e05a076ff78e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7297)

  **Call shape [`crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7297):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e083b2c7e1c12b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9226)

  **Call shape [`crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9226):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha256.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L63) · [auth_hmacsha256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af1b42114e9ab769).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7302)

  **Call shape [`crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7302):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96b912fbd8710d7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3303)

  **Call shape [`crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3303):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-77)

  Source: [crypto_auth_hmacsha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L52) · [auth_hmacsha256.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af8d29ede30e8ba5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3117)

  **Call shape [`crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3117):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-114)

  Source: [crypto_auth_hmacsha256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L30) · [auth_hmacsha256.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha256/auth_hmacsha256.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d46596dc5f5c23c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4789)

  **Call shape [`crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4789):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-101)

  Source: [crypto_auth_hmacsha512.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L24) · [auth_hmacsha512.c:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_194eab06bed6c0fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4799)

  **Call shape [`crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4799):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-69)

  Source: [crypto_auth_hmacsha512256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L24) · [auth_hmacsha512256.c:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_154adb4b3bae77f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7307)

  **Call shape [`crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7307):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha512256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91dbbb81c5de9ef4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3360)

  **Call shape [`crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3360):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-56)

  Source: [crypto_auth_hmacsha512256.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L54) · [auth_hmacsha512256.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4274a469239859c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3331)

  **Call shape [`crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3331):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_init(input_state input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-39)

  Source: [crypto_auth_hmacsha512256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L44) · [auth_hmacsha512256.c:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eaaff07c0867f23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7312)

  **Call shape [`crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7312):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha512256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_035a9201a5bde98b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9246)

  **Call shape [`crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9246):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha512256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L58) · [auth_hmacsha512256.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b8db7c5fdf895ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7317)

  **Call shape [`crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7317):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha512256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_24b60472dcd94627).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3346)

  **Call shape [`crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3346):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-47)

  Source: [crypto_auth_hmacsha512256.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L49) · [auth_hmacsha512256.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6d401919d355cdf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3127)

  **Call shape [`crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3127):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-83)

  Source: [crypto_auth_hmacsha512256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L30) · [auth_hmacsha512256.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512256/auth_hmacsha512256.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec45865cab411620).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7322)

  **Call shape [`crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7322):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha512.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a8f4657e08dbc7f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3403)

  **Call shape [`crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3403):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-86)

  Source: [crypto_auth_hmacsha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L57) · [auth_hmacsha512.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a896eb390c4b60af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3375)

  **Call shape [`crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3375):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_init(input_state input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-38)

  Source: [crypto_auth_hmacsha512.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L47) · [auth_hmacsha512.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f4e15ae7dbe53b0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7327)

  **Call shape [`crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7327):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_710cae41e80c3892).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9266)

  **Call shape [`crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9266):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha512.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L61) · [auth_hmacsha512.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cf75ed2c27946a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7332)

  **Call shape [`crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7332):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [auth_hmacsha512.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha512.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f57a9f719c7bf6bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3390)

  **Call shape [`crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3390):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-77)

  Source: [crypto_auth_hmacsha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L52) · [auth_hmacsha512.c:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ccfb3e0fc234ed0f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3137)

  **Call shape [`crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3137):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-114)

  Source: [crypto_auth_hmacsha512.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L30) · [auth_hmacsha512.c:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_auth/hmacsha512/auth_hmacsha512.c#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5854a33ab64cf428).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24863)

  This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().

  **Call shape [`mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24863):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-408)

  Source: [hmac_drbg.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L380) · [hmac_drbg.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L386)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_642521a4a248e004).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24869)

  HMAC_DRBG context initialization.

  **Call shape [`mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24869):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-33)

  Source: [hmac_drbg.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L30) · [hmac_drbg.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9acee963d3abc690).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14221)

  out_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if

  **Call shape [`mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14221):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random(input_p_rng input_output input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-382)

  Source: [hmac_drbg.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L379) · [hmac_drbg.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11ee9e8f76f7bb68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14292)

  This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if

  **Call shape [`mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14292):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-306)

  Source: [hmac_drbg.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L302) · [hmac_drbg.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b10f9e2222587a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L18954)

  This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy function failed.

  **Call shape [`mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L18954):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_reseed(input_ctx input_additional input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-210)

  Source: [hmac_drbg.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L207) · [hmac_drbg.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6672c5538fe5ed9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L19024)

  p_entropy context, the buffer to fill, and the length of the buffer. f_entropy is always called with a length that is less than or equal to the entropy length.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if the call to `f_entropy` failed.

  **Call shape [`mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L19024):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed(input_ctx input_md_info input_f_entropy input_p_entropy input_custom input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-222)

  Source: [hmac_drbg.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L216) · [hmac_drbg.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52d7173a2eee6814).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18996)

  Simplified HMAC_DRBG initialisation (for use with deterministic ECDSA)

  **Result:** `0` if successful. or
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.

  **Call shape [`mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18996):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed_buf(input_ctx input_md_info input_data input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-97)

  Source: [hmac_drbg.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L94) · [hmac_drbg.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_622c34d0b93c5147).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11590)

  The HMAC_DRBG Checkup routine.

  **Result:** `0` if successful.
  `1` if the test failed.

  **Call shape [`mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11590):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [hmac_drbg.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-503) · [hmac_drbg.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-568)

  Source: [hmac_drbg.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L421) · [hmac_drbg.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d7c399fec9194fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L19036)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Call shape [`mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L19036):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_entropy_len(input_ctx input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-289)

  Source: [hmac_drbg.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L286) · [hmac_drbg.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02abfda5a54db2d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L18977)

  This function turns prediction resistance on or off. The default value is off.

  **Call shape [`mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L18977):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-280)

  Source: [hmac_drbg.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L277) · [hmac_drbg.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf65ad5013bf240c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L18966)

  Set the reseed interval.

  **Call shape [`mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L18966):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-297)

  Source: [hmac_drbg.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L294) · [hmac_drbg.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c89cea180accd91d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L18935)

  This function updates the state of the HMAC_DRBG context.

  **Result:** `0` on success, or an error from the underlying
  hash calculation.

  **Call shape [`mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L18935):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update(input_ctx input_additional input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-43)

  Source: [hmac_drbg.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L40) · [hmac_drbg.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L268)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a3bc0eac37987444).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18909)

  This function reads and updates a seed file. The seed is added to this instance.

  **Result:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on
  reseed failure.
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if the existing
  seed file is too large.

  **Call shape [`mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18909):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-457)

  Source: [hmac_drbg.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L402) · [hmac_drbg.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85b8bc38cef8c5fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18918)

  This function writes a seed file.

  **Result:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on reseed
  failure.

  **Call shape [`mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L18918):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_write_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [hmac_drbg.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-426)

  Source: [hmac_drbg.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L389) · [hmac_drbg.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f65459252632033).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L15029)

  This function calculates the full generic HMAC on the input buffer with the provided key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L15029):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac(input_md_info input_key input_keylen input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1072)

  Source: [md.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L495) · [md.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e22a7d0ca1d07b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19297)

  This function finishes the HMAC operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Upstream usage excerpt:**

  ```c
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19297):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1026)

  Source: [md.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L456) · [md.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9ee75deb1aa92996).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24940)

  This function prepares to authenticate a new message with the same key as the previous HMAC operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Upstream usage excerpt:**

  ```c
      CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg1", out, mbedtls_md_get_size(info));

      /* compute HMAC(key, msg2_part1 | msg2_part2) */
      CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24940):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_reset(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1055)

  Source: [md.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L477) · [md.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dd67acf25fc10d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19215)

  This function sets the HMAC key and prepares to authenticate a new message.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Upstream usage excerpt:**

  ```c

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19215):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_starts(input_ctx input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-969)

  Source: [md.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L411) · [md.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f11d89508e881d6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L19191)

  This function feeds an input buffer into an ongoing HMAC computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Upstream usage excerpt:**

  ```c
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L19191):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [md.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1017)

  Source: [md.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L433) · [md.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_38720656d901e7d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14546)

  Translate hmac algorithm OID into md_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14546):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_hmac(input_oid input_md_hmac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-879) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L643) · [oid.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c070e91e68a2af3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Poly1305 and one-time authenticators

Authentication and verification use a key and the exact message byte sequence.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key` | Poly1305 takes a 32-byte one-time key; one such key belongs to one message. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Message bytes and their length; update adds a chunk of the same message. |
| `out`, `h`, `mac` | A Poly1305 result is 16 bytes. Final/finish writes the MAC, and verify reads the expected h. |
| `state`, `ctx`, `verbose` | State retains processed chunks until completion; verbose enables detailed self-test output. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4809)

  **Call shape [`crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4809):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-24)

  Source: [crypto_onetimeauth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34) · [crypto_onetimeauth.c:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e0a08d902c238b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7991)

  **Call shape [`crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7991):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_onetimeauth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-12)

  Source: [crypto_onetimeauth.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0a742400fb68cc48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3794)

  **Call shape [`crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3794):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-55)

  Source: [crypto_onetimeauth.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54) · [crypto_onetimeauth.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32d7ceed00ce6a7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3767)

  **Call shape [`crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3767):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_init(input_state input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-38)

  Source: [crypto_onetimeauth.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44) · [crypto_onetimeauth.c:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d6461aa8bc98b8aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7996)

  **Call shape [`crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7996):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_onetimeauth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-18)

  Source: [crypto_onetimeauth.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_31b504a35716f19b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9627)

  **Call shape [`crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9627):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-68)

  Source: [crypto_onetimeauth.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58) · [crypto_onetimeauth.c:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_70e827b411095391).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4819)

  **Call shape [`crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4819):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-18)

  Source: [crypto_onetimeauth_poly1305.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35) · [onetimeauth_poly1305.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6fba656353272e5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8001)

  **Call shape [`crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8001):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [onetimeauth_poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-56)

  Source: [crypto_onetimeauth_poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ac714b5a1391fe1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3753)

  **Call shape [`crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3753):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-49)

  Source: [crypto_onetimeauth_poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60) · [onetimeauth_poly1305.c:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a32bbdb92e5f34a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3724)

  **Call shape [`crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3724):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_init(input_state input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-34)

  Source: [crypto_onetimeauth_poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49) · [onetimeauth_poly1305.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_33704822936188a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8006)

  **Call shape [`crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8006):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [onetimeauth_poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-62)

  Source: [crypto_onetimeauth_poly1305.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_46921b4e2afd74a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9647)

  **Call shape [`crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9647):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-74)

  Source: [crypto_onetimeauth_poly1305.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65) · [onetimeauth_poly1305.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_25cf44e617415305).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8011)

  **Call shape [`crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8011):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [onetimeauth_poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-68)

  Source: [crypto_onetimeauth_poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a10a8278da76c41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3739)

  **Call shape [`crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3739):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-41)

  Source: [crypto_onetimeauth_poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54) · [onetimeauth_poly1305.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a68eb2f1f134d535).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3156)

  **Call shape [`crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3156):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-25)

  Source: [crypto_onetimeauth_poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42) · [onetimeauth_poly1305.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/poly1305/onetimeauth_poly1305.c#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55b5aa61e2facc05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7034)

  **Call shape [`crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7034):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_onetimeauth.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-63)

  Source: [crypto_onetimeauth.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96d99ddd863829df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8016)

  **Call shape [`crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8016):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_onetimeauth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-6)

  Source: [crypto_onetimeauth.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7552414123145dd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3781)

  **Call shape [`crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3781):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-46)

  Source: [crypto_onetimeauth.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48) · [crypto_onetimeauth.c:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_19ad26f4909f76bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3166)

  **Call shape [`crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3166):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_verify(input_h input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-31)

  Source: [crypto_onetimeauth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39) · [crypto_onetimeauth.c:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_onetimeauth/crypto_onetimeauth.c#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0d7a4634071b7538).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27666)

  Poly 1305 ---------

  **Call shape [`crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L27666):**

  ```lm2
  crypto\monocypher\crypto_poly1305(input_mac input_message input_message_size input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-443)

  Source: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e42d998e7a39d1a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27368)

  **Call shape [`crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L27368):**

  ```lm2
  crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-414)

  Source: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_3d051ae3f26dc6ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_final](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27344)

  **Call shape [`crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L27344):**

  ```lm2
  crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-367)

  Source: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b62de33bdd3f09f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_init](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27357)

  **Call shape [`crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L27357):**

  ```lm2
  crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-378)

  Source: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1d5b01688ef6eb2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_poly1305_update](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20294)

  This function generates the Poly1305 Message Authentication Code (MAC).

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20294):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_finish(input_ctx input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-326)

  Source: [poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L116) · [poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eef6f051b9d161c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L25107)

  This function releases and clears the specified Poly1305 context.

  **Call shape [`mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L25107):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-233)

  Source: [poly1305.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L68) · [poly1305.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c40006b117257cf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L25113)

  This function initializes the specified Poly1305 context.

  **Call shape [`mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L25113):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-228)

  Source: [poly1305.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L51) · [poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16f372a2e768825b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12980)

  This function calculates the Poly1305 MAC of the input buffer with the provided key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12980):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_mac(input_key input_input input_ilen input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-349)

  Source: [poly1305.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L131) · [poly1305.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2b29457685d772b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11632)

  The Poly1305 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11632):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-459)

  Source: [poly1305.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L155) · [poly1305.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0595337b25e050f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L20261)

  This function sets the one-time authentication key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L20261):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_starts(input_ctx input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-242)

  Source: [poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L78) · [poly1305.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ebfd5a517c50cc22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L20278)

  This functions feeds an input buffer into an ongoing Poly1305 computation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L20278):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [poly1305.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-270)

  Source: [poly1305.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L94) · [poly1305.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90682d3302d605bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
