# Message authentication

Message authentication — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A MAC is a message authentication code computed with a secret key. One side computes it and the other verifies it for the same data. Large messages use init, update and final; verify checks an existing code.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4437)

  **Call shape [`crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L4437):**

  ```lm2
  crypto\libsodium\crypto_auth(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-24)

  Source: [crypto_auth.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-29) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [crypto_auth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c0ba52ce84984f2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6951)

  **Call shape [`crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6951):**

  ```lm2
  crypto\libsodium\crypto_auth_bytes()
  ```

  **C implementation:** [crypto_auth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-6)

  Source: [crypto_auth.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e022e0ce201d66).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7001)

  **Call shape [`crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7001):**

  ```lm2
  crypto\libsodium\crypto_auth_keybytes()
  ```

  **C implementation:** [crypto_auth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-12)

  Source: [crypto_auth.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f957b926af37c02a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8801)

  **Call shape [`crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8801):**

  ```lm2
  crypto\libsodium\crypto_auth_keygen(input_k)
  ```

  **C implementation:** [crypto_auth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-38)

  Source: [crypto_auth.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-39) · [LMX adapter: crypto.lm2:8796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8796) · [crypto_auth.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e85cab647dfbc680).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6663)

  **Call shape [`crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6663):**

  ```lm2
  crypto\libsodium\crypto_auth_primitive()
  ```

  **C implementation:** [crypto_auth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-18)

  Source: [crypto_auth.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bb59685766adba9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2833)

  **Call shape [`crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2833):**

  ```lm2
  crypto\libsodium\crypto_auth_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-31)

  Source: [crypto_auth.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth.h&lang=en#line-34) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [crypto_auth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fcrypto_auth.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f6a07b9818f271c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L12042)

  This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).

  **Result:** `0` on success.

  **Call shape [`mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L12042):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_cmac_prf_128(input_key input_key_len input_input input_in_len input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implementation of AES-CMAC-PRF-128 defined in RFC 4615

  </details>

  **C implementation:** [cmac.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-387)

  Source: [cmac.c:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-384) · [cmac.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-203) · [LMX adapter: crypto.lm2:12025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ac0e16b86dc86be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16117)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_AUTH_FAILED if data is not authentic.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16117):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_decrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `ilen` is `0.`

  Packet-oriented decryption for AEAD/NIST_KW: public function.

  note: If the data is not authentic, then the output buffer
  is zeroed out to prevent the unauthentic plaintext being
  used, making this interface safer.

  note: For AEAD modes, the tag must be appended to the
  ciphertext, as recommended by RFC 5116.
  (NIST_KW doesn't have a separate tag.)

  </details>

  **C implementation:** [cipher.c:1665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1665)

  Source: [cipher.c:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1662) · [cipher.h:1190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1190) · [LMX adapter: crypto.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b2f92cea7a075354).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16145)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16145):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_encrypt_ext(input_ctx input_iv input_iv_len input_ad input_ad_len input_input input_ilen input_output input_output_len input_olen input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `ilen` is `0.`
  ilen + 15 is always a safe value.

  Packet-oriented encryption for AEAD/NIST_KW: public function.

  note: For AEAD modes, the tag will be appended to the
  ciphertext, as recommended by RFC 5116.
  (NIST_KW doesn't have a separate tag.)

  </details>

  **C implementation:** [cipher.c:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1614)

  Source: [cipher.c:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=en#line-1611) · [cipher.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=en#line-1139) · [LMX adapter: crypto.lm2:16079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2568bde1fa3abe31).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L13668)

  This function calculates the full generic CMAC on the input buffer with the provided key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L13668):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac(input_cipher_info input_key input_keylen input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The CMAC result is calculated as
  output = generic CMAC(cmac key, input buffer).

  note: When the CMAC implementation is supplied by an alternate
  implementation (through #MBEDTLS_CMAC_ALT), some ciphers
  may not be supported by that implementation, and thus
  return an error. Alternate implementations must support
  AES-128 and AES-256, and may support AES-192 and 3DES.

  </details>

  **C implementation:** [cmac.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-347)

  Source: [cmac.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-170) · [LMX adapter: crypto.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13651) · [cmac.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-197) · [LMX adapter: crypto.lm2:13651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d2e7a726cbf5b01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16270)

  This function finishes an ongoing CMAC operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16270):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It should be followed either by
  mbedtls_cipher_cmac_reset(), which starts another CMAC
  operation with the same key, or mbedtls_cipher_free(),
  which clears the cipher context.

  </details>

  **C implementation:** [cmac.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-268)

  Source: [cmac.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-133) · [LMX adapter: crypto.lm2:16261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16261) · [cmac.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-149) · [LMX adapter: crypto.lm2:16261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c189ed6174dc8454).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23658)

  This function starts a new CMAC operation with the same key as the previous one.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23658):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_reset(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It should be called after finishing the previous CMAC
  operation with mbedtls_cipher_cmac_finish().
  After calling this function,
  call mbedtls_cipher_cmac_update() to supply the new
  CMAC operation with data.

  </details>

  **C implementation:** [cmac.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-327)

  Source: [cmac.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-152) · [LMX adapter: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23651) · [cmac.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-168) · [LMX adapter: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23651)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f06f5bab4ac9b320).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16057)

  This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data. It must be called with an initialized cipher context.

  **Result:** `0` on success.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16057):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_starts(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Once this function has completed, data can be supplied
  to the CMAC computation by calling
  mbedtls_cipher_cmac_update().

  To start a CMAC computation using the same key as a previous
  CMAC computation, use mbedtls_cipher_cmac_finish().

  note: When the CMAC implementation is supplied by an alternate
  implementation (through #MBEDTLS_CMAC_ALT), some ciphers
  may not be supported by that implementation, and thus
  return an error. Alternate implementations must support
  AES-128 and AES-256, and may support AES-192 and 3DES.

  </details>

  **C implementation:** [cmac.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-156)

  Source: [cmac.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-75) · [LMX adapter: crypto.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16043) · [cmac.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-105) · [LMX adapter: crypto.lm2:16043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9eb517507d8b4c2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16021)

  This function feeds an input buffer into an ongoing CMAC computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Call shape [`mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L16021):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The CMAC computation must have previously been started
  by calling mbedtls_cipher_cmac_starts() or
  mbedtls_cipher_cmac_reset().

  Call this function as many times as needed to input the
  data to be authenticated.
  Once all of the required data has been input,
  call mbedtls_cipher_cmac_finish() to obtain the result
  of the CMAC operation.

  </details>

  **C implementation:** [cmac.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-198)

  Source: [cmac.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-108) · [LMX adapter: crypto.lm2:16010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16010) · [cmac.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-130) · [LMX adapter: crypto.lm2:16010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16010)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_527e85bc2a9c7fe6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312)

  The CMAC checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312):**

  ```lm2
  crypto\mbedtls\mbedtls_cmac_self_test(input_verbose)
  ```

  <a id="worked-capi_cf99d7e45cabf378"></a>
  **LMX example · `mbedtls_cmac_self_test`**

  Run the CMAC self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_cmac_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  <details>
  <summary>Details from the library documentation</summary>

  note: In case the CMAC routines are provided by an alternative
  implementation (i.e. #MBEDTLS_CMAC_ALT is defined), the
  checkup routine will succeed even if the implementation does
  not support the less widely used AES-192 or 3DES primitives.
  The self-test requires at least AES-128 and AES-256 to be
  supported by the underlying implementation.

  </details>

  **C implementation:** [cmac.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcmac.c&lang=en#line-915)

  Source: [cmac.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-226) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263) · [cmac.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcmac.h&lang=en#line-239) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf99d7e45cabf378).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24444)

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

  Example license — Apache-2.0.

  **Call shape [`psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24444):**

  ```lm2
  crypto\mbedtls\psa_mac_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the
  operation structure itself. Once aborted, the operation object
  can be reused for another operation by calling
  psa_mac_sign_setup() or psa_mac_verify_setup() again.

  You may call this function any time after the operation object has
  been initialized by one of the methods described in #psa_mac_operation_t.

  In particular, calling psa_mac_abort() after the operation has been
  terminated by a call to psa_mac_abort(), psa_mac_sign_finish() or
  psa_mac_verify_finish() is safe and has no effect.

  </details>

  **C implementation:** [psa_crypto.c:2626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2626)

  Source: [crypto.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1561) · [LMX adapter: crypto.lm2:24434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24434) · [crypto.h:1586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1586) · [LMX adapter: crypto.lm2:24434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f82cf22b2ca924a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12810)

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

  **Call shape [`psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12810):**

  ```lm2
  crypto\mbedtls\psa_mac_compute(input_key input_alg input_input input_input_length input_mac input_mac_size input_mac_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  key is not compatible with `alg.`
  alg is not supported or is not a MAC algorithm.
  mac_size is too small

  note: To verify the MAC of a message against an
  expected value, use psa_mac_verify() instead.
  Beware that comparing integrity or authenticity data such as
  MAC values with a function such as `memcmp` is risky
  because the time taken by the comparison may leak information
  about the MAC value which could allow an attacker to guess
  a valid MAC and thereby bypass security controls.

  </details>

  **C implementation:** [psa_crypto.c:2958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2958)

  Source: [crypto.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1184) · [LMX adapter: crypto.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12783) · [crypto.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1226) · [LMX adapter: crypto.lm2:12783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d47e92e105ed2d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22252)

  Return an initial value for a MAC operation object.

  **Call shape [`psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22252):**

  ```lm2
  crypto\mbedtls\psa_mac_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-153) · [LMX adapter: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22246)

  Source: [crypto.h:1311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1311) · [LMX adapter: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22246) · [crypto.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1313) · [LMX adapter: crypto.lm2:22246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36314240f19bb551).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L20947)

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

  Example license — Apache-2.0.

  **Call shape [`psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L20947):**

  ```lm2
  crypto\mbedtls\psa_mac_update(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_mac_sign_setup() or psa_mac_verify_setup()
  before calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_mac_abort().

  </details>

  **C implementation:** [psa_crypto.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2771)

  Source: [crypto.h:1439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1439) · [LMX adapter: crypto.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20932) · [crypto.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1465) · [LMX adapter: crypto.lm2:20932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20932)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1593997f40b2bd65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12713)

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

  **Call shape [`psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L12713):**

  ```lm2
  crypto\mbedtls\psa_mac_verify(input_key input_alg input_input input_input_length input_mac input_mac_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  key is not compatible with `alg.`
  alg is not supported or is not a MAC algorithm.

  </details>

  **C implementation:** [psa_crypto.c:2985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2985)

  Source: [crypto.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1234) · [LMX adapter: crypto.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12687) · [crypto.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1267) · [LMX adapter: crypto.lm2:12687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12687)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c03a37f58005a0d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20968)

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

  **Call shape [`psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20968):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_finish(input_operation input_mac input_mac_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_mac_verify_setup() before calling this function.
  This function calculates the MAC of the message formed by concatenating
  the inputs passed to preceding calls to psa_mac_update(). It then
  compares the calculated MAC with the expected MAC passed as a
  parameter to this function.

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_mac_abort().

  note: Implementations shall make the best effort to ensure that the
  comparison between the actual MAC and the expected MAC is performed
  in constant time.

  </details>

  **C implementation:** [psa_crypto.c:2864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2864)

  Source: [crypto.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1519) · [LMX adapter: crypto.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20951) · [crypto.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1557) · [LMX adapter: crypto.lm2:20951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20951)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_20e39c52d33234c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21011)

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

  **Call shape [`psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21011):**

  ```lm2
  crypto\mbedtls\psa_mac_verify_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets up the verification of the MAC
  (message authentication code) of a byte string against an expected value.

  The sequence of operations to verify a MAC is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_mac_operation_t, e.g. #PSA_MAC_OPERATION_INIT.
  -# Call psa_mac_verify_setup() to specify the algorithm and key.
  -# Call psa_mac_update() zero, one or more times, passing a fragment
  of the message each time. The MAC that is calculated is the MAC
  of the concatenation of these messages in order.
  -# At the end of the message, call psa_mac_verify_finish() to finish
  calculating the actual MAC of the message and verify it against
  the expected value.

  If an error occurs at any step after a call to psa_mac_verify_setup(), the
  operation will need to be reset by a call to psa_mac_abort(). The
  application may call psa_mac_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_mac_verify_setup(), the application must
  eventually terminate the operation through one of the following methods:
  - A successful call to psa_mac_verify_finish().
  - A call to psa_mac_abort().

  key is not compatible with `alg.`
  alg is not supported or is not a MAC algorithm.

  </details>

  **C implementation:** [psa_crypto.c:2764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2764)

  Source: [crypto.h:1377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1377) · [LMX adapter: crypto.lm2:20973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20973) · [crypto.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1435) · [LMX adapter: crypto.lm2:20973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20973)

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

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4447)

  **Call shape [`crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L4447):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-101)

  Source: [crypto_auth_hmacsha256.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-24) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [auth_hmacsha256.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_15608a5ff450979b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6956)

  **Call shape [`crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6956):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_bytes()
  ```

  **C implementation:** [auth_hmacsha256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb479689fe7f751f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2999)

  **Call shape [`crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L2999):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_final(input_state input_out)
  ```

  **C implementation:** [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-86)

  Source: [crypto_auth_hmacsha256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-58) · [LMX adapter: crypto.lm2:2991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2991) · [auth_hmacsha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eefc3d4e6e8e138).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2971)

  **Call shape [`crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L2971):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_init(input_state input_key input_keylen)
  ```

  **C implementation:** [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-38)

  Source: [crypto_auth_hmacsha256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-47) · [LMX adapter: crypto.lm2:2961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2961) · [auth_hmacsha256.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c57e05a076ff78e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6961)

  **Call shape [`crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6961):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keybytes()
  ```

  **C implementation:** [auth_hmacsha256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e083b2c7e1c12b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8811)

  **Call shape [`crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8811):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keygen(input_k)
  ```

  **C implementation:** [auth_hmacsha256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha256.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-63) · [LMX adapter: crypto.lm2:8806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8806) · [auth_hmacsha256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af1b42114e9ab769).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6966)

  **Call shape [`crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6966):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_statebytes()
  ```

  **C implementation:** [auth_hmacsha256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha256.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-44) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96b912fbd8710d7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2986)

  **Call shape [`crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L2986):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-77)

  Source: [crypto_auth_hmacsha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-52) · [LMX adapter: crypto.lm2:2976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2976) · [auth_hmacsha256.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af8d29ede30e8ba5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2804)

  **Call shape [`crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2804):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-114)

  Source: [crypto_auth_hmacsha256.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha256.h&lang=en#line-30) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [auth_hmacsha256.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha256%2Fauth_hmacsha256.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d46596dc5f5c23c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4457)

  **Call shape [`crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L4457):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-101)

  Source: [crypto_auth_hmacsha512.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-24) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [auth_hmacsha512.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_194eab06bed6c0fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4467)

  **Call shape [`crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L4467):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-69)

  Source: [crypto_auth_hmacsha512256.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-24) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [auth_hmacsha512256.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_154adb4b3bae77f3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6971)

  **Call shape [`crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6971):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_bytes()
  ```

  **C implementation:** [auth_hmacsha512256.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha512256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91dbbb81c5de9ef4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3043)

  **Call shape [`crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3043):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_final(input_state input_out)
  ```

  **C implementation:** [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-56)

  Source: [crypto_auth_hmacsha512256.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-54) · [LMX adapter: crypto.lm2:3034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3034) · [auth_hmacsha512256.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4274a469239859c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3014)

  **Call shape [`crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L3014):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_init(input_state input_key input_keylen)
  ```

  **C implementation:** [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-39)

  Source: [crypto_auth_hmacsha512256.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-44) · [LMX adapter: crypto.lm2:3004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3004) · [auth_hmacsha512256.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eaaff07c0867f23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6976)

  **Call shape [`crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6976):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
  ```

  **C implementation:** [auth_hmacsha512256.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha512256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_035a9201a5bde98b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8821)

  **Call shape [`crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8821):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keygen(input_k)
  ```

  **C implementation:** [auth_hmacsha512256.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha512256.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-58) · [LMX adapter: crypto.lm2:8816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8816) · [auth_hmacsha512256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b8db7c5fdf895ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6981)

  **Call shape [`crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6981):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
  ```

  **C implementation:** [auth_hmacsha512256.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha512256.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-41) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_24b60472dcd94627).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3029)

  **Call shape [`crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3029):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-47)

  Source: [crypto_auth_hmacsha512256.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-49) · [LMX adapter: crypto.lm2:3019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3019) · [auth_hmacsha512256.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6d401919d355cdf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2814)

  **Call shape [`crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2814):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-83)

  Source: [crypto_auth_hmacsha512256.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512256.h&lang=en#line-30) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [auth_hmacsha512256.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512256%2Fauth_hmacsha512256.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec45865cab411620).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6986)

  **Call shape [`crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6986):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_bytes()
  ```

  **C implementation:** [auth_hmacsha512.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-14)

  Source: [crypto_auth_hmacsha512.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a8f4657e08dbc7f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3086)

  **Call shape [`crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3086):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_final(input_state input_out)
  ```

  **C implementation:** [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-86)

  Source: [crypto_auth_hmacsha512.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-57) · [LMX adapter: crypto.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3078) · [auth_hmacsha512.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a896eb390c4b60af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3058)

  **Call shape [`crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L3058):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_init(input_state input_key input_keylen)
  ```

  **C implementation:** [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-38)

  Source: [crypto_auth_hmacsha512.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-47) · [LMX adapter: crypto.lm2:3048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3048) · [auth_hmacsha512.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f4e15ae7dbe53b0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6991)

  **Call shape [`crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6991):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keybytes()
  ```

  **C implementation:** [auth_hmacsha512.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-20)

  Source: [crypto_auth_hmacsha512.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_710cae41e80c3892).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8831)

  **Call shape [`crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8831):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keygen(input_k)
  ```

  **C implementation:** [auth_hmacsha512.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-32)

  Source: [crypto_auth_hmacsha512.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-61) · [LMX adapter: crypto.lm2:8826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8826) · [auth_hmacsha512.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cf75ed2c27946a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6996)

  **Call shape [`crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6996):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_statebytes()
  ```

  **C implementation:** [auth_hmacsha512.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-26)

  Source: [crypto_auth_hmacsha512.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-44) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f57a9f719c7bf6bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3073)

  **Call shape [`crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3073):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_update(input_state input_in input_inlen)
  ```

  **C implementation:** [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-77)

  Source: [crypto_auth_hmacsha512.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-52) · [LMX adapter: crypto.lm2:3063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3063) · [auth_hmacsha512.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ccfb3e0fc234ed0f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2824)

  **Call shape [`crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2824):**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-114)

  Source: [crypto_auth_hmacsha512.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_auth_hmacsha512.h&lang=en#line-30) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [auth_hmacsha512.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_auth%2Fhmacsha512%2Fauth_hmacsha512.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5854a33ab64cf428).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23947)

  This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().

  **Call shape [`mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23947):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_free(input_ctx)
  ```

  **C implementation:** [hmac_drbg.c:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-408)

  Source: [hmac_drbg.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-380) · [LMX adapter: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23942) · [hmac_drbg.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-386) · [LMX adapter: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_642521a4a248e004).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23953)

  HMAC_DRBG context initialization.

  **Call shape [`mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23953):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function makes the context ready for mbedtls_hmac_drbg_seed(),
  mbedtls_hmac_drbg_seed_buf() or mbedtls_hmac_drbg_free().

  HMAC_DRBG context initialization

  note: The reseed interval is #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL
  by default. Override this value by calling
  mbedtls_hmac_drbg_set_reseed_interval().

  </details>

  **C implementation:** [hmac_drbg.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-33)

  Source: [hmac_drbg.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-30) · [hmac_drbg.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-104) · [LMX adapter: crypto.lm2:23942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9acee963d3abc690).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13259)

  out_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if

  **Call shape [`mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13259):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random(input_p_rng input_output input_out_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  HMAC_DRBG random function

  </details>

  **C implementation:** [hmac_drbg.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-382)

  Source: [hmac_drbg.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-379) · [hmac_drbg.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-365) · [LMX adapter: crypto.lm2:13247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11ee9e8f76f7bb68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13330)

  This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if

  **Call shape [`mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13330):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function automatically reseeds if the reseed counter is exceeded
  or prediction resistance is enabled.

  output_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.
  add_len > #MBEDTLS_HMAC_DRBG_MAX_INPUT.

  HMAC_DRBG random function with optional additional data:
  10.1.2.5 (arabic) + 9.3 (Roman)

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [hmac_drbg.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-306)

  Source: [hmac_drbg.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-302) · [hmac_drbg.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-315) · [LMX adapter: crypto.lm2:13298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b10f9e2222587a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17968)

  This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy function failed.

  **Call shape [`mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17968):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_reseed(input_ctx input_additional input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  HMAC_DRBG reseeding: 10.1.2.4 + 9.2

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [hmac_drbg.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-210)

  Source: [hmac_drbg.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-207) · [hmac_drbg.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-288) · [LMX adapter: crypto.lm2:17953](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17953)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6672c5538fe5ed9a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L18038)

  p_entropy context, the buffer to fill, and the length of the buffer. f_entropy is always called with a length that is less than or equal to the entropy length.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if the call to `f_entropy` failed.

  **Call shape [`mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L18038):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed(input_ctx input_md_info input_f_entropy input_p_entropy input_custom input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  HMAC_DRBG initialisation (10.1.2.3 + 9.1)

  The nonce is not passed as a separate parameter but extracted
  from the entropy source as suggested in 8.6.7.

  </details>

  **C implementation:** [hmac_drbg.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-222)

  Source: [hmac_drbg.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-216) · [hmac_drbg.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-159) · [LMX adapter: crypto.lm2:18015](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52d7173a2eee6814).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18010)

  Simplified HMAC_DRBG initialisation (for use with deterministic ECDSA)

  **Result:** `0` if successful. or
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.

  **Call shape [`mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L18010):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed_buf(input_ctx input_md_info input_data input_data_len)
  ```

  **C implementation:** [hmac_drbg.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-97)

  Source: [hmac_drbg.c:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-94) · [hmac_drbg.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-208) · [LMX adapter: crypto.lm2:17996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17996)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_622c34d0b93c5147).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10354)

  The HMAC_DRBG Checkup routine.

  **Result:** `0` if successful.
  `1` if the test failed.

  **Call shape [`mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10354):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_self_test(input_verbose)
  ```

  <a id="worked-capi_3d7c399fec9194fc"></a>
  **LMX example · `mbedtls_hmac_drbg_self_test`**

  Run the HMAC_DRBG self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_hmac_drbg_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation — source variants:** [hmac_drbg.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-503) · [hmac_drbg.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-568)

  Source: [hmac_drbg.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-421) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263) · [hmac_drbg.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-427) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d7c399fec9194fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L18050)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Call shape [`mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L18050):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_entropy_len(input_ctx input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See the documentation of mbedtls_hmac_drbg_seed() for the default value.

  Set entropy length grabbed for seeding

  </details>

  **C implementation:** [hmac_drbg.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-289)

  Source: [hmac_drbg.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-286) · [hmac_drbg.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-241) · [LMX adapter: crypto.lm2:18043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02abfda5a54db2d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17991)

  This function turns prediction resistance on or off. The default value is off.

  **Call shape [`mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17991):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set prediction resistance

  note: If enabled, entropy is gathered at the beginning of
  every call to mbedtls_hmac_drbg_random_with_add()
  or mbedtls_hmac_drbg_random().
  Only use this if your entropy source has sufficient
  throughput.

  </details>

  **C implementation:** [hmac_drbg.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-280)

  Source: [hmac_drbg.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-277) · [hmac_drbg.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-225) · [LMX adapter: crypto.lm2:17984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf65ad5013bf240c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17980)

  Set the reseed interval.

  **Call shape [`mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17980):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The reseed interval is the number of calls to mbedtls_hmac_drbg_random()
  or mbedtls_hmac_drbg_random_with_add() after which the entropy function
  is called again.

  The default value is #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL.

  Set reseed interval

  </details>

  **C implementation:** [hmac_drbg.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-297)

  Source: [hmac_drbg.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-294) · [hmac_drbg.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-253) · [LMX adapter: crypto.lm2:17973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c89cea180accd91d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17949)

  This function updates the state of the HMAC_DRBG context.

  **Result:** `0` on success, or an error from the underlying
  hash calculation.

  **Call shape [`mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17949):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update(input_ctx input_additional input_add_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  HMAC_DRBG update, using optional additional data (10.1.2.2)

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [hmac_drbg.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-43)

  Source: [hmac_drbg.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-40) · [hmac_drbg.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-268) · [LMX adapter: crypto.lm2:17937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a3bc0eac37987444).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17923)

  This function reads and updates a seed file. The seed is added to this instance.

  **Result:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on
  reseed failure.
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if the existing
  seed file is too large.

  **Call shape [`mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17923):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update_seed_file(input_ctx input_path)
  ```

  **C implementation:** [hmac_drbg.c:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-457)

  Source: [hmac_drbg.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-402) · [LMX adapter: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17912) · [hmac_drbg.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-416) · [LMX adapter: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85b8bc38cef8c5fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17932)

  This function writes a seed file.

  **Result:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on reseed
  failure.

  **Call shape [`mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17932):**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_write_seed_file(input_ctx input_path)
  ```

  **C implementation:** [hmac_drbg.c:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhmac_drbg.c&lang=en#line-426)

  Source: [hmac_drbg.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-389) · [LMX adapter: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17912) · [hmac_drbg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhmac_drbg.h&lang=en#line-400) · [LMX adapter: crypto.lm2:17912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f65459252632033).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14066)

  This function calculates the full generic HMAC on the input buffer with the provided key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L14066):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac(input_md_info input_key input_keylen input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The HMAC result is calculated as
  output = generic HMAC(hmac key, input buffer).

  </details>

  **C implementation:** [md.c:1072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1072)

  Source: [md.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-495) · [LMX adapter: crypto.lm2:14049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14049) · [md.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-518) · [LMX adapter: crypto.lm2:14049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14049)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e22a7d0ca1d07b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18311)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18311):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function after mbedtls_md_hmac_starts() and
  mbedtls_md_hmac_update() to get the HMAC value. Afterwards
  you may either call mbedtls_md_free() to clear the context,
  or call mbedtls_md_hmac_reset() to reuse the context with
  the same HMAC key.

  </details>

  **C implementation:** [md.c:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1026)

  Source: [md.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-456) · [LMX adapter: crypto.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18294) · [md.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-475) · [LMX adapter: crypto.lm2:18294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9ee75deb1aa92996).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24024)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L24024):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_reset(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You may call this function after mbedtls_md_hmac_finish().
  Afterwards call mbedtls_md_hmac_update() to pass the new
  input.

  </details>

  **C implementation:** [md.c:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1055)

  Source: [md.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-477) · [LMX adapter: crypto.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24017) · [md.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-493) · [LMX adapter: crypto.lm2:24017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24017)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dd67acf25fc10d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18229)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18229):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_starts(input_ctx input_key input_keylen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function after mbedtls_md_setup(), to use
  the MD context for an HMAC calculation, then call
  mbedtls_md_hmac_update() to provide the input data, and
  mbedtls_md_hmac_finish() to get the HMAC value.

  </details>

  **C implementation:** [md.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-969)

  Source: [md.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-411) · [LMX adapter: crypto.lm2:18218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18218) · [md.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-430) · [LMX adapter: crypto.lm2:18218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f11d89508e881d6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L18205)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L18205):**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call mbedtls_md_hmac_starts() or mbedtls_md_hmac_reset()
  before calling this function.
  You may call this function multiple times to pass the
  input piecewise.
  Afterwards, call mbedtls_md_hmac_finish().

  </details>

  **C implementation:** [md.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-1017)

  Source: [md.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-433) · [LMX adapter: crypto.lm2:18194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18194) · [md.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-453) · [LMX adapter: crypto.lm2:18194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18194)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_38720656d901e7d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L13584)

  Translate hmac algorithm OID into md_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L13584):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_hmac(input_oid input_md_hmac)
  ```

  **Macro-generated implementation:** [oid.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-879) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-643) · [LMX adapter: crypto.lm2:13575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13575) · [oid.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-651) · [LMX adapter: crypto.lm2:13575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13575)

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

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4477)

  **Call shape [`crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L4477):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-24)

  Source: [crypto_onetimeauth.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-34) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [crypto_onetimeauth.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e0a08d902c238b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7655)

  **Call shape [`crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7655):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_bytes()
  ```

  **C implementation:** [crypto_onetimeauth.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-12)

  Source: [crypto_onetimeauth.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-23) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0a742400fb68cc48).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3474)

  **Call shape [`crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L3474):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_final(input_state input_out)
  ```

  **C implementation:** [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-55)

  Source: [crypto_onetimeauth.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-54) · [LMX adapter: crypto.lm2:3466](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3466) · [crypto_onetimeauth.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32d7ceed00ce6a7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3447)

  **Call shape [`crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L3447):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_init(input_state input_key)
  ```

  **C implementation:** [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-38)

  Source: [crypto_onetimeauth.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-44) · [LMX adapter: crypto.lm2:3438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3438) · [crypto_onetimeauth.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d6461aa8bc98b8aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7660)

  **Call shape [`crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7660):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keybytes()
  ```

  **C implementation:** [crypto_onetimeauth.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-18)

  Source: [crypto_onetimeauth.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-27) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_31b504a35716f19b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8924)

  **Call shape [`crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8924):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keygen(input_k)
  ```

  **C implementation:** [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-68)

  Source: [crypto_onetimeauth.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-58) · [LMX adapter: crypto.lm2:8919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8919) · [crypto_onetimeauth.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_70e827b411095391).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4487)

  **Call shape [`crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4487):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-18)

  Source: [crypto_onetimeauth_poly1305.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-35) · [LMX adapter: crypto.lm2:4426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4426) · [onetimeauth_poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6fba656353272e5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665)

  **Call shape [`crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
  ```

  **C implementation:** [onetimeauth_poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-56)

  Source: [crypto_onetimeauth_poly1305.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-28) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ac714b5a1391fe1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3433)

  **Call shape [`crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L3433):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_final(input_state input_out)
  ```

  **C implementation:** [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-49)

  Source: [crypto_onetimeauth_poly1305.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-60) · [LMX adapter: crypto.lm2:3424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3424) · [onetimeauth_poly1305.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a32bbdb92e5f34a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3404)

  **Call shape [`crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L3404):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_init(input_state input_key)
  ```

  **C implementation:** [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-34)

  Source: [crypto_onetimeauth_poly1305.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-49) · [LMX adapter: crypto.lm2:3395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3395) · [onetimeauth_poly1305.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_33704822936188a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670)

  **Call shape [`crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
  ```

  **C implementation:** [onetimeauth_poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-62)

  Source: [crypto_onetimeauth_poly1305.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-32) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_46921b4e2afd74a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8934)

  **Call shape [`crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8934):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keygen(input_k)
  ```

  **C implementation:** [onetimeauth_poly1305.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-74)

  Source: [crypto_onetimeauth_poly1305.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-65) · [LMX adapter: crypto.lm2:8929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8929) · [onetimeauth_poly1305.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_25cf44e617415305).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675)

  **Call shape [`crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
  ```

  **C implementation:** [onetimeauth_poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-68)

  Source: [crypto_onetimeauth_poly1305.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a10a8278da76c41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3419)

  **Call shape [`crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L3419):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_update(input_state input_in input_inlen)
  ```

  **C implementation:** [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-41)

  Source: [crypto_onetimeauth_poly1305.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-54) · [LMX adapter: crypto.lm2:3409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3409) · [onetimeauth_poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a68eb2f1f134d535).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2843)

  **Call shape [`crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2843):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-25)

  Source: [crypto_onetimeauth_poly1305.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth_poly1305.h&lang=en#line-42) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [onetimeauth_poly1305.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fpoly1305%2Fonetimeauth_poly1305.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55b5aa61e2facc05).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6698)

  **Call shape [`crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6698):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_primitive()
  ```

  **C implementation:** [crypto_onetimeauth.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-63)

  Source: [crypto_onetimeauth.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-31) · [LMX adapter: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96d99ddd863829df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7680)

  **Call shape [`crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7680):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_statebytes()
  ```

  **C implementation:** [crypto_onetimeauth.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-6)

  Source: [crypto_onetimeauth.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-19) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7552414123145dd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3461)

  **Call shape [`crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L3461):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_update(input_state input_in input_inlen)
  ```

  **C implementation:** [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-46)

  Source: [crypto_onetimeauth.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-48) · [LMX adapter: crypto.lm2:3452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3452) · [crypto_onetimeauth.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_19ad26f4909f76bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2853)

  **Call shape [`crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2853):**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_verify(input_h input_in input_inlen input_k)
  ```

  **C implementation:** [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-31)

  Source: [crypto_onetimeauth.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_onetimeauth.h&lang=en#line-39) · [LMX adapter: crypto.lm2:2792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2792) · [crypto_onetimeauth.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_onetimeauth%2Fcrypto_onetimeauth.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0d7a4634071b7538).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L26828)

  Poly 1305 ---------

  **Call shape [`crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L26828):**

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

  **C implementation:** [monocypher.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-443)

  Source: [monocypher.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-276) · [LMX adapter: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26816) · [monocypher.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-284) · [LMX adapter: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26816)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e42d998e7a39d1a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:284 (monocypher: crypto_poly1305)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-284) · [LMX adapter: crypto.lm2:26816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26816)

- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L26527)

  **Call shape [`crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L26527):**

  ```lm2
  crypto\monocypher\crypto_poly1305_final(input_ctx input_mac)
  ```

  **C implementation:** [monocypher.c:414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-414)

  Source: [monocypher.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-302) · [LMX adapter: crypto.lm2:26520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26520)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_3d051ae3f26dc6ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:302 (monocypher: crypto_poly1305_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-302) · [LMX adapter: crypto.lm2:26520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26520)

- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L26500)

  **Call shape [`crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L26500):**

  ```lm2
  crypto\monocypher\crypto_poly1305_init(input_ctx input_key)
  ```

  **C implementation:** [monocypher.c:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-367)

  Source: [monocypher.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-299) · [LMX adapter: crypto.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26493)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b62de33bdd3f09f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:299 (monocypher: crypto_poly1305_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-299) · [LMX adapter: crypto.lm2:26493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26493)

- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L26515)

  **Call shape [`crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L26515):**

  ```lm2
  crypto\monocypher\crypto_poly1305_update(input_ctx input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-378)

  Source: [monocypher.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-300) · [LMX adapter: crypto.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26505)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1d5b01688ef6eb2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:300 (monocypher: crypto_poly1305_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-300) · [LMX adapter: crypto.lm2:26505](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26505)

- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19295)

  This function generates the Poly1305 Message Authentication Code (MAC).

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19295):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_finish(input_ctx input_mac)
  ```

  **C implementation:** [poly1305.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-326)

  Source: [poly1305.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-116) · [LMX adapter: crypto.lm2:19284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19284) · [poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-128) · [LMX adapter: crypto.lm2:19284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eef6f051b9d161c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L24192)

  This function releases and clears the specified Poly1305 context.

  **Call shape [`mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L24192):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_free(input_ctx)
  ```

  **C implementation:** [poly1305.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-233)

  Source: [poly1305.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-68) · [LMX adapter: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24186) · [poly1305.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-76) · [LMX adapter: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c40006b117257cf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L24198)

  This function initializes the specified Poly1305 context.

  **Call shape [`mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L24198):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context.

  It is usually followed by a call to
  mbedtls_poly1305_starts(), then one or more calls to
  mbedtls_poly1305_update(), then one call to
  mbedtls_poly1305_finish(), then finally
  mbedtls_poly1305_free().

  </details>

  **C implementation:** [poly1305.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-228)

  Source: [poly1305.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-51) · [LMX adapter: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24186) · [poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-66) · [LMX adapter: crypto.lm2:24186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16f372a2e768825b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12020)

  This function calculates the Poly1305 MAC of the input buffer with the provided key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12020):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_mac(input_key input_input input_ilen input_mac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The key must be unique and unpredictable for each
  invocation of Poly1305.

  </details>

  **C implementation:** [poly1305.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-349)

  Source: [poly1305.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-131) · [LMX adapter: crypto.lm2:12006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12006) · [poly1305.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-149) · [LMX adapter: crypto.lm2:12006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12006)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2b29457685d772b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10396)

  The Poly1305 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10396):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_self_test(input_verbose)
  ```

  <a id="worked-capi_0595337b25e050f6"></a>
  **LMX example · `mbedtls_poly1305_self_test`**

  Run the POLY1305 self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_poly1305_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [poly1305.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-459)

  Source: [poly1305.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-155) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263) · [poly1305.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-161) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0595337b25e050f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19262)

  This function sets the one-time authentication key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19262):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_starts(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The key must be unique and unpredictable for each
  invocation of Poly1305.

  </details>

  **C implementation:** [poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-242)

  Source: [poly1305.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-78) · [LMX adapter: crypto.lm2:19252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19252) · [poly1305.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-91) · [LMX adapter: crypto.lm2:19252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ebfd5a517c50cc22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L19279)

  This functions feeds an input buffer into an ongoing Poly1305 computation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L19279):**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is called between `mbedtls_cipher_poly1305_starts`() and
  mbedtls_cipher_poly1305_finish().
  It can be called repeatedly to process a stream of data.

  </details>

  **C implementation:** [poly1305.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpoly1305.c&lang=en#line-270)

  Source: [poly1305.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-94) · [LMX adapter: crypto.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19267) · [poly1305.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpoly1305.h&lang=en#line-112) · [LMX adapter: crypto.lm2:19267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90682d3302d605bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
