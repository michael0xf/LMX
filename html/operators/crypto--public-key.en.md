# Asymmetric encryption and keys

Asymmetric encryption and keys — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

These operations use public and private keys for key-pair preparation, encryption, decryption and related checks. For RSA, padding and hash parameters are part of the operation choice; box operations also take the peers’ keys and a nonce.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

<a id="purpose-public-key"></a>
## Asymmetric encryption and keys

### Protected messages between peers

Peer keys and a nonce define the message context; open verifies and decrypts the received result.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt takes the recipient public key and sender secret key; open takes the sender public key and local secret key. Keypair writes both keys; a seed reproduces the pair. |
| `m`, `mlen`, `c`, `clen` | M is plaintext and c ciphertext; encrypt reads m and writes c, while open reads c and writes m. Lengths are bytes. |
| `n`, `mac`, `k` | N is the nonce for the selected box primitive; detached stores the MAC separately. Beforenm writes shared key k, and afternm reads that prepared key. |

Key/nonce/MAC buffers use their family’s sizes. Low-level padded box/open uses a zero prefix according to ZEROBYTES/BOXZEROBYTES; easy and detached take a message without that prefix.

- [`crypto\crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4532)

  **Call shape [`crypto_box`](../../docs/core_catalog/bindings/crypto.lm2#L4532):**

  ```lm2
  crypto\libsodium\crypto_box(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-101)

  Source: [crypto_box.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-151) · [LMX adapter: crypto.lm2:4516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4516) · [crypto_box.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f7ea63dae2d65a18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4651)

  **Call shape [`crypto_box_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4651):**

  ```lm2
  crypto\libsodium\crypto_box_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_box.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-85)

  Source: [crypto_box.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-163) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [crypto_box.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_25341e770e5b0e77).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4059)

  **Call shape [`crypto_box_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L4059):**

  ```lm2
  crypto\libsodium\crypto_box_beforenm(input_k input_pk input_sk)
  ```

  **C implementation:** [crypto_box.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-78)

  Source: [crypto_box.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-95) · [LMX adapter: crypto.lm2:4048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4048) · [crypto_box.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cdf9fa6e3640be40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007)

  -- Precomputation interface --

  **Call shape [`crypto_box_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7007):**

  ```lm2
  crypto\libsodium\crypto_box_beforenmbytes()
  ```

  **C implementation:** [crypto_box.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-23)

  Source: [crypto_box.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-88) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789) · [crypto_box.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-92) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96a8fd1c9797f2dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012)

  **Call shape [`crypto_box_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7012):**

  ```lm2
  crypto\libsodium\crypto_box_boxzerobytes()
  ```

  **C implementation:** [crypto_box.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-41)

  Source: [crypto_box.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-148) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90a67baf49fb8edb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5121)

  **Call shape [`crypto_box_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5121):**

  ```lm2
  crypto\libsodium\crypto_box_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box_easy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-21)

  Source: [crypto_box.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-73) · [LMX adapter: crypto.lm2:5089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5089) · [crypto_box_easy.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_84443439cbccdad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5178)

  **Call shape [`crypto_box_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5178):**

  ```lm2
  crypto\libsodium\crypto_box_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_box_easy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-13)

  Source: [crypto_box.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-111) · [LMX adapter: crypto.lm2:5150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5150) · [crypto_box_easy.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ef569d53e6e290da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4571)

  **Call shape [`crypto_box_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4571):**

  ```lm2
  crypto\libsodium\crypto_box_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box_easy.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-52)

  Source: [crypto_box.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-61) · [LMX adapter: crypto.lm2:4516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4516) · [crypto_box_easy.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61dfce327634c93c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4684)

  **Call shape [`crypto_box_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4684):**

  ```lm2
  crypto\libsodium\crypto_box_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_box_easy.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-40)

  Source: [crypto_box.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-100) · [LMX adapter: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4637) · [crypto_box_easy.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fb36dd3c87632f7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8658)

  **Call shape [`crypto_box_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8658):**

  ```lm2
  crypto\libsodium\crypto_box_keypair(input_pk input_sk)
  ```

  **C implementation:** [crypto_box.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-72)

  Source: [crypto_box.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-57) · [LMX adapter: crypto.lm2:8634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8634) · [crypto_box.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8880c0e4885b1f72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7103)

  **Call shape [`crypto_box_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7103):**

  ```lm2
  crypto\libsodium\crypto_box_macbytes()
  ```

  **C implementation:** [crypto_box.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-47)

  Source: [crypto_box.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-41) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5677616029ea101c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7108)

  **Call shape [`crypto_box_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7108):**

  ```lm2
  crypto\libsodium\crypto_box_messagebytes_max()
  ```

  **C implementation:** [crypto_box.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-53)

  Source: [crypto_box.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-45) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_040b59364b040e34).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7113)

  **Call shape [`crypto_box_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7113):**

  ```lm2
  crypto\libsodium\crypto_box_noncebytes()
  ```

  **C implementation:** [crypto_box.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-29)

  Source: [crypto_box.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-37) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_680d0db8ab601f4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4619)

  **Call shape [`crypto_box_open`](../../docs/core_catalog/bindings/crypto.lm2#L4619):**

  ```lm2
  crypto\libsodium\crypto_box_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-109)

  Source: [crypto_box.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-157) · [LMX adapter: crypto.lm2:4575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4575) · [crypto_box.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ede653abf675cd3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4854)

  **Call shape [`crypto_box_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4854):**

  ```lm2
  crypto\libsodium\crypto_box_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_box.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-93)

  Source: [crypto_box.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-168) · [LMX adapter: crypto.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4816) · [crypto_box.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e599498ea4abe2aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4356)

  **Call shape [`crypto_box_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4356):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box_easy.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-74)

  Source: [crypto_box.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-80) · [LMX adapter: crypto.lm2:4325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4325) · [crypto_box_easy.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_23c0782bfa09636a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4296)

  **Call shape [`crypto_box_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4296):**

  ```lm2
  crypto\libsodium\crypto_box_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [crypto_box_easy.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-64)

  Source: [crypto_box.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-117) · [LMX adapter: crypto.lm2:4269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4269) · [crypto_box_easy.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d89f88b5f169fb6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4632)

  **Call shape [`crypto_box_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4632):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [crypto_box_easy.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-105)

  Source: [crypto_box.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-67) · [LMX adapter: crypto.lm2:4575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4575) · [crypto_box_easy.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1a2749c1c87cd27d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4865)

  **Call shape [`crypto_box_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4865):**

  ```lm2
  crypto\libsodium\crypto_box_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_box_easy.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-92)

  Source: [crypto_box.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-105) · [LMX adapter: crypto.lm2:4816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4816) · [crypto_box_easy.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_easy.c&lang=en#line-92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e72706bb6d951477).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6668)

  **Call shape [`crypto_box_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6668):**

  ```lm2
  crypto\libsodium\crypto_box_primitive()
  ```

  **C implementation:** [crypto_box.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-59)

  Source: [crypto_box.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-49) · [LMX adapter: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63329f1af3265a81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7118)

  **Call shape [`crypto_box_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7118):**

  ```lm2
  crypto\libsodium\crypto_box_publickeybytes()
  ```

  **C implementation:** [crypto_box.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-11)

  Source: [crypto_box.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96d992bdc4473110).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4422)

  **Call shape [`crypto_box_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4422):**

  ```lm2
  crypto\libsodium\crypto_box_seal(input_c input_m input_mlen input_pk)
  ```

  **C implementation:** [crypto_box_seal.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=en#line-25)

  Source: [crypto_box.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-130) · [LMX adapter: crypto.lm2:4403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4f90dc5fe63b38a0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4934)

  **Call shape [`crypto_box_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4934):**

  ```lm2
  crypto\libsodium\crypto_box_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  **C implementation:** [crypto_box_seal.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=en#line-49)

  Source: [crypto_box.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-135) · [LMX adapter: crypto.lm2:4913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4913)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e770a2403075e51c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7124)

  -- Ephemeral SK interface --

  **Call shape [`crypto_box_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7124):**

  ```lm2
  crypto\libsodium\crypto_box_sealbytes()
  ```

  <a id="worked-capi_39d9f51ab3f8ce99"></a>
  **LMX example · `crypto_box_sealbytes`**

  Compare the result of `crypto_box_sealbytes` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_box_sealbytes()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [crypto_box_seal.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box_seal.c&lang=en#line-67)

  Source: [crypto_box.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-123) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789) · [crypto_box.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-127) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39d9f51ab3f8ce99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7129)

  **Call shape [`crypto_box_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7129):**

  ```lm2
  crypto\libsodium\crypto_box_secretkeybytes()
  ```

  **C implementation:** [crypto_box.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-17)

  Source: [crypto_box.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d73c82280fd71d0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5063)

  **Call shape [`crypto_box_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5063):**

  ```lm2
  crypto\libsodium\crypto_box_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [crypto_box.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-65)

  Source: [crypto_box.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-52) · [LMX adapter: crypto.lm2:5032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5032) · [crypto_box.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d9e73ef4971ef6e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7134)

  **Call shape [`crypto_box_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7134):**

  ```lm2
  crypto\libsodium\crypto_box_seedbytes()
  ```

  **C implementation:** [crypto_box.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-5)

  Source: [crypto_box.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_604567f425eeb66d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7140)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_box_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7140):**

  ```lm2
  crypto\libsodium\crypto_box_zerobytes()
  ```

  **C implementation:** [crypto_box.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcrypto_box.c&lang=en#line-35)

  Source: [crypto_box.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-140) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789) · [crypto_box.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box.h&lang=en#line-144) · [LMX adapter: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6789)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91a7712d6e64cd44).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Public-key contexts

A context combines a key, its format and supported encryption and verification operations.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `pk`, `pub`, `prv`, `info`, `type`, `pk_type`, `key_id`, `attributes` | A PK context selects the type and key; pub/prv are pair contexts, and a PSA key ID connects PK to a PSA key. Attributes specify a created or imported key. |
| `key`, `keylen`, `pwd`, `pwdlen`, `path`, `password` | Parse takes key contents and a length or a file path; encrypted keys take a separate password. PEM keylen includes the terminating NUL. |
| `input`, `ilen`, `output`, `olen`, `osize`, `buf`, `size` | Encrypt/decrypt reads input and writes output with capacity osize; olen receives the written length. A writer takes its own buffer and size. |
| `md_alg`, `hash`, `hash_len`, `sig`, `sig_len`, `options`, `rs_ctx` | Verify takes a hash and signature; md_alg/options select the verification scheme, and a restart context retains intermediate work. |
| `f_rng`, `p_rng`, `usage`, `alg` | An RNG receives its state; usage/alg specify the permitted operation when creating a PSA-backed PK. |
| `p`, `end`, `start`, `items`, `pkcs7`, `buflen` | ASN.1 parsing advances `*p` toward `end`; public-key writing moves backward from `*p`, bounded by `start`. `items` receives key debug fields. `pkcs7` is a SignedData object and `buflen` its DER input length. |
| `input_length`, `output_size`, `output_length`, `salt`, `salt_length` | PSA takes `input_length` bytes and `output_size` bytes of capacity, then writes the output size to `output_length`. For RSA-OAEP, `salt` is the optional label of `salt_length` bytes; PKCS#1 v1.5 does not use it. |

- [`crypto\mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14275)

  Tell if a context can do the operation given by type

  **Result:** 1 if the context can do operations on the given type.
  0 if the context cannot do the operations on the given
  type. This is always the case for a context that has
  been initialized but not set up, or that has been
  cleared with mbedtls_pk_free().

  **Call shape [`mbedtls_pk_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L14275):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do(input_ctx input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Tell if a PK can do the operations of the given type

  </details>

  **C implementation:** [pk.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-252)

  Source: [pk.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-249) · [pk.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-447) · [LMX adapter: crypto.lm2:14264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14264)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2b95ea5e89daa5c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14296)

  Tell if context can do the operation given by PSA algorithm

  **Result:** 1 if the context can do operations on the given type.
  0 if the context cannot do the operations on the given
  type, for non-allowed algorithms and usage flags, or
  for a context that has been initialized but not set up
  or that has been cleared with mbedtls_pk_free().

  **Call shape [`mbedtls_pk_can_do_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14296):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_can_do_ext(input_ctx input_alg input_usage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Tell if a PK can do the operations of the given PSA algorithm

  warning: Since the set of allowed algorithms and usage flags may be
  expanded in the future, the return value `0` should not
  be taken in account for non-allowed algorithms and usage
  flags.

  </details>

  **C implementation:** [pk.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-268)

  Source: [pk.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-265) · [pk.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-462) · [LMX adapter: crypto.lm2:14280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d49b80fdecf3b50f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L14342)

  Check if a public-private pair of keys matches.

  **Result:** `0` on success (keys were checked and match each other).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE if the keys could not
  be checked - in that case they may or may not match.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA if a context is invalid.
  Another non-zero value if the keys do not match.

  **Call shape [`mbedtls_pk_check_pair`](../../docs/core_catalog/bindings/crypto.lm2#L14342):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_check_pair(input_pub input_prv input_f_rng input_p_rng)
  ```

  **C implementation:** [pk.c:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1513)

  Source: [pk.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-985) · [LMX adapter: crypto.lm2:14328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14328) · [pk.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-999) · [LMX adapter: crypto.lm2:14328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14328)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8107234d0d1b37ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12950)

  Create a PK context starting from a key stored in PSA. This key: - must be exportable and - must be an RSA or EC key pair or public key (FFDH is not supported in PK).

  **Result:** 0 on success.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA in case the provided input
  parameters are not correct.

  **Call shape [`mbedtls_pk_copy_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12950):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_from_psa(input_key_id input_pk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The resulting PK object will be a transparent type:
  - #MBEDTLS_PK_RSA for RSA keys or
  - #MBEDTLS_PK_ECKEY for EC keys.

  Once this functions returns the PK object will be completely
  independent from the original PSA key that it was generated
  from.
  Calling mbedtls_pk_sign(), mbedtls_pk_verify(),
  mbedtls_pk_encrypt(), mbedtls_pk_decrypt() on the resulting
  PK context will perform the corresponding algorithm for that
  PK context type.
  * For ECDSA, the choice of deterministic vs randomized will
  be based on the compile-time setting #MBEDTLS_ECDSA_DETERMINISTIC.
  * For an RSA key, the output PK context will allow both
  encrypt/decrypt and sign/verify regardless of the original
  key's policy.
  The original key's policy determines the output key's padding
  mode: PCKS1 v2.1 is set if the PSA key policy is OAEP or PSS,
  otherwise PKCS1 v1.5 is set.

  </details>

  **C implementation:** [pk.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1076)

  Source: [pk.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-654) · [LMX adapter: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12940) · [pk.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-688) · [LMX adapter: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93031c841a29fd03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12958)

  Create a PK context for the public key of a PSA key.

  **Result:** 0 on success.
  MBEDTLS_ERR_PK_BAD_INPUT_DATA in case the provided input
  parameters are not correct.

  **Call shape [`mbedtls_pk_copy_public_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12958):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_copy_public_from_psa(input_key_id input_pk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be an RSA or ECC key. It can be either a
  public key or a key pair, and only the public key is copied.
  The resulting PK object will be a transparent type:
  - #MBEDTLS_PK_RSA for RSA keys or
  - #MBEDTLS_PK_ECKEY for EC keys.

  Once this functions returns the PK object will be completely
  independent from the original PSA key that it was generated
  from.
  Calling mbedtls_pk_verify() or
  mbedtls_pk_encrypt() on the resulting
  PK context will perform the corresponding algorithm for that
  PK context type.

  For an RSA key, the output PK context will allow both
  encrypt and verify regardless of the original key's policy.
  The original key's policy determines the output key's padding
  mode: PCKS1 v2.1 is set if the PSA key policy is OAEP or PSS,
  otherwise PKCS1 v1.5 is set.

  </details>

  **C implementation:** [pk.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1082)

  Source: [pk.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-690) · [LMX adapter: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12940) · [pk.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-721) · [LMX adapter: crypto.lm2:12940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d04346454d8f90b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L14378)

  Export debug information

  **Result:** 0 on success or MBEDTLS_ERR_PK_BAD_INPUT_DATA

  **Call shape [`mbedtls_pk_debug`](../../docs/core_catalog/bindings/crypto.lm2#L14378):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_debug(input_ctx input_items)
  ```

  **C implementation:** [pk.c:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1564)

  Source: [pk.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1004) · [LMX adapter: crypto.lm2:14369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14369) · [pk.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1012) · [LMX adapter: crypto.lm2:14369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec512e73bd701ac8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19033)

  Decrypt message (including padding if relevant).

  **Result:** 0 on success, or a specific error code.

  **Call shape [`mbedtls_pk_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19033):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_decrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: When using PKCS#1 v1.5 (see note below), this is an
  inherently dangerous function (CWE-242) and the return value
  is sensitive, see mbedtls_rsa_rsaes_pkcs1_v15_decrypt().

  note: For keys of type #MBEDTLS_PK_RSA, the encryption algorithm is
  either PKCS#1 v1.5 or OAEP, depending on the padding mode in
  the underlying RSA context. For a pk object constructed by
  parsing, this is PKCS#1 v1.5 by default.

  </details>

  **C implementation:** [pk.c:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1473)

  Source: [pk.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-930) · [LMX adapter: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19012) · [pk.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-954) · [LMX adapter: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19012)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d8ffe3657dabed3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L10198)

  Quick access to an EC context inside a PK context.

  **Result:** The internal EC context held by the PK context, or NULL.

  **Call shape [`mbedtls_pk_ec`](../../docs/core_catalog/bindings/crypto.lm2#L10198):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_ec(input_pk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function can only be used when the type of the context, as
  returned by mbedtls_pk_get_type(), is #MBEDTLS_PK_ECKEY,
  #MBEDTLS_PK_ECKEY_DH, or #MBEDTLS_PK_ECDSA.
  Ensuring that is the caller's responsibility.
  Alternatively, you can check whether this function returns NULL.

  </details>

  **Implementation in header:** [pk.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1067) · [LMX adapter: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10190)

  Source: [pk.h:1056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1056) · [LMX adapter: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10190) · [pk.h:1067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1067) · [LMX adapter: crypto.lm2:10190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d08ecb10caa4cdd2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19047)

  Encrypt message (including padding if relevant).

  **Result:** 0 on success, or a specific error code.

  **Call shape [`mbedtls_pk_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19047):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_encrypt(input_ctx input_input input_ilen input_output input_olen input_osize input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: For keys of type #MBEDTLS_PK_RSA, the signature algorithm is
  either PKCS#1 v1.5 or OAEP, depending on the padding mode in
  the underlying RSA context. For a pk object constructed by
  parsing, this is PKCS#1 v1.5 by default.

  note: `f_rng` is used for padding generation.

  </details>

  **C implementation:** [pk.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1493)

  Source: [pk.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-959) · [LMX adapter: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19012) · [pk.h:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-980) · [LMX adapter: crypto.lm2:19012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19012)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d9cf6c8f299b4cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L24120)

  Free the components of a #mbedtls_pk_context.

  **Call shape [`mbedtls_pk_free`](../../docs/core_catalog/bindings/crypto.lm2#L24120):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free (the components of) a mbedtls_pk_context

  note: For contexts that have been set up with
  mbedtls_pk_setup_opaque(), this does not free the underlying
  PSA key and you still need to call psa_destroy_key()
  independently if you want to destroy that key.

  </details>

  **C implementation:** [pk.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-84)

  Source: [pk.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-81) · [pk.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-315) · [LMX adapter: crypto.lm2:24114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a5ab55270d7d5500).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23228)

  Get the size in bits of the underlying key

  **Result:** Key size in bits, or 0 on error

  **Call shape [`mbedtls_pk_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23228):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_bitlen(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get key size in bits

  </details>

  **C implementation:** [pk.c:1550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1550)

  Source: [pk.c:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1547) · [pk.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-426) · [LMX adapter: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f35c66358fa8b2fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23235)

  Get the length in bytes of the underlying key

  **Result:** Key length in bytes, or 0 on error

  **Call shape [`mbedtls_pk_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23235):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_len(input_ctx)
  ```

  <a id="worked-capi_0c98c202987af0aa"></a>
  **LMX example · `mbedtls_pk_get_len`**

  Compare the result of `mbedtls_pk_get_len` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_pk_get_len(ctx)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [pk.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-442) · [LMX adapter: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23221)

  Source: [pk.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-435) · [LMX adapter: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23221) · [pk.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-442) · [LMX adapter: crypto.lm2:23221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c98c202987af0aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L23206)

  Access the type name

  **Result:** Type name on success, or "invalid PK"

  **Call shape [`mbedtls_pk_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L23206):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_name(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Access the PK type name

  </details>

  **C implementation:** [pk.c:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1581)

  Source: [pk.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1578) · [pk.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1014) · [LMX adapter: crypto.lm2:23199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_31bfe5f6d6318b19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L14323)

  Determine valid PSA attributes that can be used to import a key into PSA.

  **Result:** 0 on success.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if `pk` does not contain
  a key of the type identified in `attributes.`
  Another error code on other failures.

  **Call shape [`mbedtls_pk_get_psa_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L14323):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_psa_attributes(input_pk input_usage input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The attributes determined by this function are suitable
  for calling mbedtls_pk_import_into_psa() to create
  a PSA key with the same key material.

  The typical flow of operations involving this function is
  ```
  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  int ret = mbedtls_pk_get_psa_attributes(pk, &attributes);
  if (ret != 0) ...; // error handling omitted
  // Tweak attributes if desired
  psa_key_id_t key_id = 0;
  ret = mbedtls_pk_import_into_psa(pk, &attributes, &key_id);
  if (ret != 0) ...; // error handling omitted
  ```

  attributes will contain a public key type.
  - #PSA_KEY_USAGE_SIGN_HASH: `pk` must contain a
  key pair. The output `attributes` will contain a
  key pair type, and the usage policy will allow
  #PSA_KEY_USAGE_VERIFY_HASH as well as
  #PSA_KEY_USAGE_SIGN_HASH.
  - #PSA_KEY_USAGE_SIGN_MESSAGE: `pk` must contain a
  key pair. The output `attributes` will contain a
  key pair type, and the usage policy will allow
  #PSA_KEY_USAGE_VERIFY_MESSAGE as well as
  #PSA_KEY_USAGE_SIGN_MESSAGE.
  - #PSA_KEY_USAGE_VERIFY_HASH: The output
  attributes will contain a public key type.
  - #PSA_KEY_USAGE_VERIFY_MESSAGE: The output
  attributes will contain a public key type.
  usage. If the PK context contains a public key,
  the key type is a public key type.
  - The key's policy is determined by the key type and
  the `usage` parameter. The usage always allows
  usage, exporting and copying the key, and
  possibly other permissions as documented for the
  usage parameter.
  The permitted algorithm policy is determined as follows
  based on the #mbedtls_pk_type_t type of `pk`,
  the chosen `usage` and other factors:
  - #MBEDTLS_PK_RSA whose underlying
  #mbedtls_rsa_context has the padding mode
  #MBEDTLS_RSA_PKCS_V15:
  #PSA_ALG_RSA_PKCS1V15_SIGN(#PSA_ALG_ANY_HASH)
  if `usage` is SIGN/VERIFY, and
  #PSA_ALG_RSA_PKCS1V15_CRYPT
  if `usage` is ENCRYPT/DECRYPT.
  - #MBEDTLS_PK_RSA whose underlying
  #mbedtls_rsa_context has the padding mode
  #MBEDTLS_RSA_PKCS_V21 and the digest type
  corresponding to the PSA algorithm `hash`:
  #PSA_ALG_RSA_PSS_ANY_SALT(#PSA_ALG_ANY_HASH)
  if `usage` is SIGN/VERIFY, and
  #PSA_ALG_RSA_OAEP(`hash`)
  if `usage` is ENCRYPT/DECRYPT.
  - #MBEDTLS_PK_RSA_ALT: not supported.
  - #MBEDTLS_PK_ECDSA or #MBEDTLS_PK_ECKEY
  if `usage` is SIGN/VERIFY:
  #PSA_ALG_DETERMINISTIC_ECDSA(#PSA_ALG_ANY_HASH)
  if #MBEDTLS_ECDSA_DETERMINISTIC is enabled,
  otherwise #PSA_ALG_ECDSA(#PSA_ALG_ANY_HASH).
  - #MBEDTLS_PK_ECKEY_DH or #MBEDTLS_PK_ECKEY
  if `usage` is DERIVE:
  #PSA_ALG_ECDH.
  - #MBEDTLS_PK_OPAQUE: same as the primary algorithm
  set for the underlying PSA key, except that
  sign/decrypt flags are removed if the type is
  set to a public key type.
  The underlying key must allow `usage.`
  Note that the enrollment algorithm set with
  psa_set_key_enrollment_algorithm() is not copied.

  note: This function does not support RSA-alt contexts
  (set up with mbedtls_pk_setup_rsa_alt()).

  </details>

  **C implementation:** [pk.c:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-425)

  Source: [pk.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-494) · [LMX adapter: crypto.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14301) · [pk.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-603) · [LMX adapter: crypto.lm2:14301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a50e63960ac5933d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23217)

  Get the key type

  **Result:** Type on success.
  #MBEDTLS_PK_NONE for a context that has not been set up.

  **Call shape [`mbedtls_pk_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23217):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_get_type(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Access the PK type

  </details>

  **C implementation:** [pk.c:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1593)

  Source: [pk.c:1590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1590) · [pk.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1023) · [LMX adapter: crypto.lm2:23210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23210)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6fa96dfead3d1562).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14364)

  Import a key into the PSA key store.

  **Result:** 0 on success.
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if `pk` does not contain
  a key of the type identified in `attributes.`
  Another error code on other failures.

  **Call shape [`mbedtls_pk_import_into_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14364):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_import_into_psa(input_pk input_attributes input_key_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function is equivalent to calling psa_import_key()
  with the key material from `pk.`

  The typical way to use this function is:
  -# Call mbedtls_pk_get_psa_attributes() to obtain
  attributes for the given key.
  -# If desired, modify the attributes, for example:
  - To create a persistent key, call
  psa_set_key_identifier() and optionally
  psa_set_key_lifetime().
  - To import only the public part of a key pair:

  psa_set_key_type(&attributes,
  PSA_KEY_TYPE_PUBLIC_KEY_OF_KEY_PAIR(
  psa_get_key_type(&attributes)));
  - Restrict the key usage if desired.
  -# Call mbedtls_pk_import_into_psa().

  note: This function does not support RSA-alt contexts
  (set up with mbedtls_pk_setup_rsa_alt()).

  </details>

  **C implementation:** [pk.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-895)

  Source: [pk.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-607) · [LMX adapter: crypto.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14347) · [pk.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-650) · [LMX adapter: crypto.lm2:14347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14347)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da3f0c10419d964a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L11387)

  Return information associated with the given PK type

  **Result:** The PK info associated with the type or NULL if not found.

  **Call shape [`mbedtls_pk_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L11387):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_info_from_type(input_pk_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get pk_info structure from type

  </details>

  **C implementation:** [pk.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-135)

  Source: [pk.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-132) · [pk.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-298) · [LMX adapter: crypto.lm2:11380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bf6c4de3bd09274a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L24126)

  Initialize a #mbedtls_pk_context (as NONE).

  **Call shape [`mbedtls_pk_init`](../../docs/core_catalog/bindings/crypto.lm2#L24126):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialise a mbedtls_pk_context

  </details>

  **C implementation:** [pk.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-66)

  Source: [pk.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-63) · [pk.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-307) · [LMX adapter: crypto.lm2:24114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8546f429adf56f98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L19007)

  Parse a private key in PEM or DER format

  **Result:** 0 if successful, or a specific PK or PEM error code

  **Call shape [`mbedtls_pk_parse_key`](../../docs/core_catalog/bindings/crypto.lm2#L19007):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_key(input_ctx input_key input_keylen input_pwd input_pwdlen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: On entry, ctx must be empty, either freshly initialised
  with mbedtls_pk_init() or reset with mbedtls_pk_free(). If you need a
  specific key type, check the result with mbedtls_pk_can_do().

  note: The key is also checked for correctness.

  </details>

  **C implementation:** [pkparse.c:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-973)

  Source: [pk.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1082) · [LMX adapter: crypto.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18984) · [pk.h:1116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1116) · [LMX adapter: crypto.lm2:18984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7a609588ee961337).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18945)

  Load and parse a private key

  **Result:** 0 if successful, or a specific PK or PEM error code

  **Call shape [`mbedtls_pk_parse_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18945):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_keyfile(input_ctx input_path input_password input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: On entry, ctx must be empty, either freshly initialised
  with mbedtls_pk_init() or reset with mbedtls_pk_free(). If you need a
  specific key type, check the result with mbedtls_pk_can_do().

  note: The key is also checked for correctness.

  </details>

  **C implementation:** [pkparse.c:1347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-1347)

  Source: [pk.h:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1155) · [LMX adapter: crypto.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18929) · [pk.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1181) · [LMX adapter: crypto.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18929)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_254dfd4c6ae848c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L18979)

  Parse a public key in PEM or DER format

  **Result:** 0 if successful, or a specific PK or PEM error code

  **Call shape [`mbedtls_pk_parse_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L18979):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_key(input_ctx input_key input_keylen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a public key

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: On entry, ctx must be empty, either freshly initialised
  with mbedtls_pk_init() or reset with mbedtls_pk_free(). If you need a
  specific key type, check the result with mbedtls_pk_can_do().

  note: For compressed points, see #MBEDTLS_ECP_PF_COMPRESSED for
  limitations.

  note: The key is also checked for correctness.

  </details>

  **C implementation:** [pkparse.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-1180)

  Source: [pkparse.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-1177) · [pk.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1122) · [LMX adapter: crypto.lm2:18966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a641d8fd4ac8cb84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18924)

  Load and parse a public key

  **Result:** 0 if successful, or a specific PK or PEM error code

  **Call shape [`mbedtls_pk_parse_public_keyfile`](../../docs/core_catalog/bindings/crypto.lm2#L18924):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_public_keyfile(input_ctx input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: On entry, ctx must be empty, either freshly initialised
  with mbedtls_pk_init() or reset with mbedtls_pk_free(). If
  you need a specific key type, check the result with
  mbedtls_pk_can_do().

  note: The key is also checked for correctness.

  </details>

  **C implementation:** [pkparse.c:1374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-1374)

  Source: [pk.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1186) · [LMX adapter: crypto.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18915) · [pk.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1202) · [LMX adapter: crypto.lm2:18915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18915)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32125b301ff6ecb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21801)

  Parse a SubjectPublicKeyInfo DER structure

  **Result:** 0 if successful, or a specific PK error code

  **Call shape [`mbedtls_pk_parse_subpubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21801):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_parse_subpubkey(input_p input_end input_pk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SubjectPublicKeyInfo  ::=  SEQUENCE  {
  algorithm            AlgorithmIdentifier,
  subjectPublicKey     BIT STRING }

  </details>

  **C implementation:** [pkparse.c:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-517)

  Source: [pkparse.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkparse.c&lang=en#line-512) · [pk.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1270) · [LMX adapter: crypto.lm2:21790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21790)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_308de695d08b630d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24137)

  Free the components of a restart context

  **Call shape [`mbedtls_pk_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24137):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_free(input_ctx)
  ```

  **C implementation:** [pk.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-118)

  Source: [pk.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-337) · [LMX adapter: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24131) · [pk.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-343) · [LMX adapter: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25cdef416491fad8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24143)

  Initialize a restart context

  **Call shape [`mbedtls_pk_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24143):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_restart_init(input_ctx)
  ```

  **C implementation:** [pk.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-109)

  Source: [pk.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-329) · [LMX adapter: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24131) · [pk.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-335) · [LMX adapter: crypto.lm2:24131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c58c82c36ba84d1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19195)

  Initialize a PK context with the information given and allocates the type-specific PK subcontext.

  **Result:** 0 on success,
  MBEDTLS_ERR_PK_BAD_INPUT_DATA on invalid input,
  MBEDTLS_ERR_PK_ALLOC_FAILED on allocation failure.

  **Call shape [`mbedtls_pk_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19195):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup(input_ctx input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_pk_setup_rsa_alt() instead.

  Initialise context

  note: For contexts holding an RSA-alt key, use

  </details>

  **C implementation:** [pk.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-161)

  Source: [pk.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-158) · [pk.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-346) · [LMX adapter: crypto.lm2:19185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d64be4ff96709c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L18961)

  Initialize a PK context to wrap a PSA key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_PK_BAD_INPUT_DATA on invalid input (context already
  used, invalid key identifier).
  #MBEDTLS_ERR_PK_FEATURE_UNAVAILABLE if the key is not an ECC or
  RSA key pair.
  #MBEDTLS_ERR_PK_ALLOC_FAILED on allocation failure.

  **Call shape [`mbedtls_pk_setup_opaque`](../../docs/core_catalog/bindings/crypto.lm2#L18961):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_opaque(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function creates a PK context which wraps a PSA key. The PSA wrapped
  key must be an EC or RSA key pair (DH is not suported in the PK module).

  Under the hood PSA functions will be used to perform the required
  operations and, based on the key type, used algorithms will be:
  * EC:
  * verify, verify_ext, sign, sign_ext: ECDSA.
  * RSA:
  * sign, decrypt: use the primary algorithm in the wrapped PSA key;
  * sign_ext: RSA PSS if the pk_type is #MBEDTLS_PK_RSASSA_PSS, otherwise
  it falls back to the sign() case;
  * verify, verify_ext, encrypt: not supported.

  In order for the above operations to succeed, the policy of the wrapped PSA
  key must allow the specified algorithm.

  Opaque PK contexts wrapping an EC keys also support `mbedtls_pk_check_pair`(),
  whereas RSA ones do not.

  Initialise a PSA-wrapping context

  warning: The PSA wrapped key must remain valid as long as the wrapping PK
  context is in use, that is at least between the point this function
  is called and the point mbedtls_pk_free() is called on this context.

  </details>

  **C implementation:** [pk.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-181)

  Source: [pk.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-178) · [pk.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-364) · [LMX adapter: crypto.lm2:18950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18950)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32b3db19a789645c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19097)

  Verify signature (including padding if relevant).

  **Result:** 0 on success (signature is valid),
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH if there is a valid
  signature in `sig` but its length is less than `sig_len`,
  or a specific error code.

  **Call shape [`mbedtls_pk_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19097):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  hash is the DigestInfo structure used by RFC 8017
  §9.2 steps 3–6. If `md_alg` is a valid hash
  algorithm then `hash` is the digest itself, and this
  function calculates the DigestInfo encoding internally.

  Verify a signature

  note: For keys of type #MBEDTLS_PK_RSA, the signature algorithm is
  either PKCS#1 v1.5 or PSS (accepting any salt length),
  depending on the padding mode in the underlying RSA context.
  For a pk object constructed by parsing, this is PKCS#1 v1.5
  by default. Use mbedtls_pk_verify_ext() to explicitly select
  a different algorithm.

  </details>

  **C implementation:** [pk.c:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1187)

  Source: [pk.c:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1184) · [pk.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-724) · [LMX adapter: crypto.lm2:19077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19077)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d6a590d7bdebf3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12397)

  Verify signature, with options. (Includes verification of the padding depending on type.)

  **Result:** 0 on success (signature is valid),
  #MBEDTLS_ERR_PK_TYPE_MISMATCH if the PK context can't be
  used for this type of signatures,
  #MBEDTLS_ERR_PK_SIG_LEN_MISMATCH if there is a valid
  signature in `sig` but its length is less than `sig_len`,
  or a specific error code.

  **Call shape [`mbedtls_pk_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12397):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_ext(input_type input_options input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Verify a signature with options

  note: If hash_len is 0, then the length associated with md_alg
  is used instead, or an error returned if it is invalid.

  note: md_alg may be MBEDTLS_MD_NONE, only if hash_len != 0

  note: If type is MBEDTLS_PK_RSASSA_PSS, then options must point
  to a mbedtls_pk_rsassa_pss_options structure,
  otherwise it must be NULL. Note that if
  #MBEDTLS_USE_PSA_CRYPTO is defined, the salt length is not
  verified as PSA_ALG_RSA_PSS_ANY_SALT is used.

  </details>

  **C implementation:** [pk.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1198)

  Source: [pk.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1195) · [pk.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-784) · [LMX adapter: crypto.lm2:12374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68472de8d1629442).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L19072)

  Restartable version of `mbedtls_pk_verify`()

  **Result:** See `mbedtls_pk_verify`(), or
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Call shape [`mbedtls_pk_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L19072):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_verify_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_len input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ecp_set_max_ops() to reduce blocking for ECC
  operations. For RSA, same as `mbedtls_pk_verify`().

  Verify a signature (restartable)

  note: Performs the same job as `mbedtls_pk_verify`(), but can
  return early and restart according to the limit set with

  </details>

  **C implementation:** [pk.c:1137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1137)

  Source: [pk.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1134) · [pk.h:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-758) · [LMX adapter: crypto.lm2:19052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19052)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_baf4c1f361578b5c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L14395)

  Write a private key to a PKCS#1 or SEC1 DER structure

  **Result:** length of data written if successful, or a specific
  error code

  **Call shape [`mbedtls_pk_write_key_der`](../../docs/core_catalog/bindings/crypto.lm2#L14395):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_der(input_ctx input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a private key to a PKCS#1 or SEC1 DER structure

  Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  </details>

  **C implementation:** [pkwrite.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-514)

  Source: [pk.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1207) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383) · [pk.h:1220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1220) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9aea9817f8491cf2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14404)

  Write a private key to a PKCS#1 or SEC1 PEM string

  **Result:** 0 if successful, or a specific error code

  **Call shape [`mbedtls_pk_write_key_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14404):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_key_pem(input_ctx input_buf input_size)
  ```

  **C implementation:** [pkwrite.c:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-581)

  Source: [pk.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1250) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383) · [pk.h:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1260) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ffb36a8de4eba15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21941)

  Write a subjectPublicKey to ASN.1 data

  **Result:** the length written or a negative error code

  **Call shape [`mbedtls_pk_write_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L21941):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey(input_p input_start input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a subjectPublicKey to ASN.1 data

  Note: function works backwards in data buffer

  ***************************************************************************
  Public functions for writing private/public DER keys.
  ****************************************************************************

  </details>

  **C implementation:** [pkwrite.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-421)

  Source: [pkwrite.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-418) · [pk.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1285) · [LMX adapter: crypto.lm2:21930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21930)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_525201d459a7171a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L14414)

  Write a public key to a SubjectPublicKeyInfo DER structure

  **Result:** length of data written if successful, or a specific
  error code

  **Call shape [`mbedtls_pk_write_pubkey_der`](../../docs/core_catalog/bindings/crypto.lm2#L14414):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_der(input_ctx input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a public key to a SubjectPublicKeyInfo DER structure

  Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  </details>

  **C implementation:** [pkwrite.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-447)

  Source: [pk.h:1222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1222) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383) · [pk.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1235) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9579e4bee48d51ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14423)

  Write a public key to a PEM string

  **Result:** 0 if successful, or a specific error code

  **Call shape [`mbedtls_pk_write_pubkey_pem`](../../docs/core_catalog/bindings/crypto.lm2#L14423):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_write_pubkey_pem(input_ctx input_buf input_size)
  ```

  **C implementation:** [pkwrite.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkwrite.c&lang=en#line-554)

  Source: [pk.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1238) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383) · [pk.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1248) · [LMX adapter: crypto.lm2:14383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e6a89cc11152952a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L24154)

  Unallocate all PKCS #7 data and zeroize the memory. It doesn't free `pkcs7` itself. This should be done by the caller.

  **Call shape [`mbedtls_pkcs7_free`](../../docs/core_catalog/bindings/crypto.lm2#L24154):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_free(input_pkcs7)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unallocate all pkcs7 data

  </details>

  **C implementation:** [pkcs7.c:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-761)

  Source: [pkcs7.c:758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-758) · [pkcs7.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-240) · [LMX adapter: crypto.lm2:24148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9489ce524b072228).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L24160)

  Initialize mbedtls_pkcs7 structure.

  **Call shape [`mbedtls_pkcs7_init`](../../docs/core_catalog/bindings/crypto.lm2#L24160):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_init(input_pkcs7)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initializes the mbedtls_pkcs7 structure.

  </details>

  **C implementation:** [pkcs7.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-35)

  Source: [pkcs7.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-32) · [pkcs7.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-150) · [LMX adapter: crypto.lm2:24148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7748819bca37d704).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L19212)

  Parse a single DER formatted PKCS #7 detached signature.

  **Result:** The `mbedtls_pkcs7_type` of `buf`, if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_pkcs7_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L19212):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_parse_der(input_pkcs7 input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buf. In particular, `buf` may be destroyed or reused
  after this call returns.

  note: This function makes an internal copy of the PKCS #7 buffer
  note: Signatures with internal data are not supported.

  </details>

  **C implementation:** [pkcs7.c:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-553)

  Source: [pkcs7.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-157) · [LMX adapter: crypto.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19200) · [pkcs7.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-173) · [LMX adapter: crypto.lm2:19200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8bec2419e34e334b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12538)

  Decrypt a short message with a private key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_ASYMMETRIC_DECRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INVALID_PADDING \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_asymmetric_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12538):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_decrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: When `alg` is #PSA_ALG_RSA_PKCS1V15_CRYPT, this is an
  inherently dangerous function (CWE-242): unless it is used
  in a side channel free and safe way, the calling code
  is vulnerable.
  Specifically, callers need to ensure an adversary cannot
  distinguish between success, #PSA_ERROR_INVALID_PADDING and
  #PSA_ERROR_BUFFER_TOO_SMALL. Also, in the latter two cases,
  the values of the output bytes must be ignored, again
  without revealing whether that's the case.

  </details>

  **C implementation:** [psa_crypto.c:3515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3515)

  Source: [crypto.h:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3136) · [LMX adapter: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12503) · [crypto.h:3197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3197) · [LMX adapter: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3af4f8f0e3a217f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12565)

  Encrypt a short message with a public key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_ASYMMETRIC_ENCRYPT_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_asymmetric_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12565):**

  ```lm2
  crypto\mbedtls\psa_asymmetric_encrypt(input_key input_alg input_input input_input_length input_salt input_salt_length input_output input_output_size input_output_length)
  ```

  **C implementation:** [psa_crypto.c:3456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3456)

  Source: [crypto.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3075) · [LMX adapter: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12503) · [crypto.h:3126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3126) · [LMX adapter: crypto.lm2:12503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_22aaa933232a0d8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### RSA: keys, padding and operations

The context stores key components and selected parameters; operations use that prepared context.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `pub`, `prv`, `dst`, `src`, `key` | An RSA context holds key parameters; pair checking takes public/private contexts, and copy takes source and destination. |
| `N`, `P`, `Q`, `D`, `E`, `DP`, `DQ`, `QP` | RSA components are modulus N, primes P/Q, private/public exponents D/E and CRT parameters. Raw import/export uses separate byte lengths. |
| `nbits`, `exponent`, `f_rng`, `p_rng` | Generation takes modulus width in bits, public exponent and an RNG with its state. |
| `padding`, `hash_id`, `label`, `label_len`, `mgf1_hash_id`, `expected_salt_len` | Padding/hash select the PKCS#1 scheme; OAEP takes a separate label, and PSS takes an MGF1 hash and expected salt length. |
| `input`, `output`, `output_max_len`, `olen`, `hash`, `hashlen`, `sig` | RSA operations take input/hash/signature in the selected scheme’s format. Decrypt is limited by output_max_len and writes the length to olen. |
| `decrypt_func`, `sign_func`, `key_len_func` | Callbacks perform external RSA-key operations and report key size. |
| `N_len`, `P_len`, `Q_len`, `D_len`, `E_len`, `ilen`, `md_alg`, `pk` | `N_len`…`E_len` are raw-import input lengths or raw-export capacities. `ilen` is the encrypted message length in bytes; `md_alg` selects the verified hash algorithm. `pk` is the generic key container from which an RSA context is obtained. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L10210)

  Quick access to an RSA context inside a PK context.

  **Result:** The internal RSA context held by the PK context, or NULL.

  **Call shape [`mbedtls_pk_rsa`](../../docs/core_catalog/bindings/crypto.lm2#L10210):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_rsa(input_pk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function can only be used when the type of the context, as
  returned by mbedtls_pk_get_type(), is #MBEDTLS_PK_RSA.
  Ensuring that is the caller's responsibility.
  Alternatively, you can check whether this function returns NULL.

  </details>

  **Implementation in header:** [pk.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1044) · [LMX adapter: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10202)

  Source: [pk.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1034) · [LMX adapter: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10202) · [pk.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-1044) · [LMX adapter: crypto.lm2:10202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29f715854c3614be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L19180)

  Initialize an RSA-alt context

  **Result:** 0 on success, or MBEDTLS_ERR_PK_BAD_INPUT_DATA if the
  context wasn't already initialized as RSA_ALT.

  **Call shape [`mbedtls_pk_setup_rsa_alt`](../../docs/core_catalog/bindings/crypto.lm2#L19180):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_setup_rsa_alt(input_ctx input_key input_decrypt_func input_sign_func input_key_len_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function replaces `mbedtls_pk_setup`() for RSA-alt.

  </details>

  **C implementation:** [pk.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-220)

  Source: [pk.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-405) · [LMX adapter: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19165) · [pk.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-420) · [LMX adapter: crypto.lm2:19165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16f01f0b9033ed11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L23247)

  This function checks if a context contains an RSA private key and perform basic consistency checks.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L23247):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_privkey(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check for the consistency of all fields in an RSA private key context

  note: The consistency checks performed by this function not only
  ensure that mbedtls_rsa_private() can be called successfully
  on the given context, but that the various parameters are
  mutually consistent with high probability, in the sense that
  mbedtls_rsa_public() and mbedtls_rsa_private() are inverses.

  warning: This function should catch accidental misconfigurations
  like swapping of parameters, but it cannot establish full
  trust in neither the quality nor the consistency of the key
  material that was used to setup the given RSA context:
  <ul><li>Consistency: Imported parameters that are irrelevant
  for the implementation might be silently dropped. If dropped,
  the current function does not have access to them,
  and therefore cannot check them. See mbedtls_rsa_complete().
  If you want to check the consistency of the entire
  content of a PKCS1-encoded RSA private key, for example, you
  should use mbedtls_rsa_validate_params() before setting
  up the RSA context.
  Additionally, if the implementation performs empirical checks,
  these checks substantiate but do not guarantee consistency.</li>
  <li>Quality: This function is not expected to perform
  extended quality assessments like checking that the prime
  factors are safe. Additionally, it is the responsibility of the
  user to ensure the trustworthiness of the source of his RSA
  parameters, which goes beyond what is effectively checkable
  by the library.</li></ul>

  </details>

  **C implementation:** [rsa.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1180)

  Source: [rsa.c:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1177) · [rsa.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-488) · [LMX adapter: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a45d9135d59c5d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L23298)

  This function checks a public-private RSA key pair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L23298):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pub_priv(input_pub input_prv)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It checks each of the contexts, and makes sure they match.

  Check if contexts holding a public and private key match

  </details>

  **C implementation:** [rsa.c:1205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1205)

  Source: [rsa.c:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1202) · [rsa.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-526) · [LMX adapter: crypto.lm2:23290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23290)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90c8e067237fabc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L23254)

  This function checks if a context contains at least an RSA public key.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L23254):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_check_pubkey(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the function runs successfully, it is guaranteed that
  enough information is present to perform an RSA public key
  operation using mbedtls_rsa_public().

  Check a public RSA key

  </details>

  **C implementation:** [rsa.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1158)

  Source: [rsa.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1155) · [rsa.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-472) · [LMX adapter: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ae5dfbf4c871e606).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24248)

  This function completes an RSA context from a set of imported core parameters.

  **Result:** `0` on success.
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA if the attempted derivations
  failed.

  **Call shape [`mbedtls_rsa_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24248):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_complete(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To setup an RSA public key, precisely `N` and `E`
  must have been imported.

  To setup an RSA private key, sufficient information must
  be present for the other parameters to be derivable.

  The default implementation supports the following:
  <ul><li>Derive `P`, `Q` from `N`, `D`, `E.`</li>
  <li>Derive `N`, `D` from `P`, `Q`, `E.`</li></ul>
  Alternative implementations need not support these.

  If this function runs successfully, it guarantees that
  the RSA context can be used for RSA operations without
  the risk of failure or crash.

  warning: This function need not perform consistency checks
  for the imported parameters. In particular, parameters that
  are not needed by the implementation might be silently
  discarded and left unchecked. To check the consistency
  of the key material, see mbedtls_rsa_check_privkey().

  </details>

  **C implementation:** [rsa.c:723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-723)

  Source: [rsa.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-275) · [LMX adapter: crypto.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24241) · [rsa.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-307) · [LMX adapter: crypto.lm2:24241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93e7a084d69c1bd9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19561)

  This function copies the components of an RSA context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory allocation failure.

  **Call shape [`mbedtls_rsa_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19561):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_copy(input_dst input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy the components of an RSA key

  </details>

  **C implementation:** [rsa.c:2828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2828)

  Source: [rsa.c:2825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2825) · [rsa.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1134) · [LMX adapter: crypto.lm2:19552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19552)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e9a421b92d72e9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L14446)

  This function exports the core parameters of an RSA key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED if exporting the
  requested parameters cannot be done due to missing
  functionality or because of security policies.
  A non-zero return code on any other failure.

  **Call shape [`mbedtls_rsa_export`](../../docs/core_catalog/bindings/crypto.lm2#L14446):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export(input_ctx input_N input_P input_Q input_D input_E)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this function runs successfully, the non-NULL buffers
  pointed to by `N`, `P`, `Q`, `D`, and `E` are fully
  written, with additional unused space filled leading by
  zero Bytes.

  Possible reasons for returning
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED:<ul>
  <li>An alternative RSA implementation is in use, which
  stores the key externally, and either cannot or should
  not export it into RAM.</li>
  <li>A SW or HW implementation might not support a certain
  deduction. For example, `P`, `Q` from `N`, `D`,
  and `E` if the former are not part of the
  implementation.</li></ul>

  If the function fails due to an unsupported operation,
  the RSA context stays intact and remains usable.

  </details>

  **C implementation:** [rsa.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-873)

  Source: [rsa.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-309) · [LMX adapter: crypto.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14428) · [rsa.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-349) · [LMX adapter: crypto.lm2:14428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14428)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dac373e97dafe62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L14462)

  This function exports CRT parameters of a private RSA key.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_rsa_export_crt`](../../docs/core_catalog/bindings/crypto.lm2#L14462):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_crt(input_ctx input_DP input_DQ input_QP)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Export CRT parameters
  This must also be implemented if CRT is not used, for being able to
  write DER encoded RSA keys. The helper function mbedtls_rsa_deduce_crt
  can be used in this case.

  note: Alternative RSA implementations not using CRT-parameters
  internally can implement this function based on
  mbedtls_rsa_deduce_opt().

  </details>

  **C implementation:** [rsa.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-916)

  Source: [rsa.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-910) · [rsa.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-407) · [LMX adapter: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19a011ef9d36d7fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L14499)

  This function exports core parameters of an RSA key in raw big-endian binary format.

  **Result:** `0` on success.
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED if exporting the
  requested parameters cannot be done due to missing
  functionality or because of security policies.
  A non-zero return code on any other failure.

  **Call shape [`mbedtls_rsa_export_raw`](../../docs/core_catalog/bindings/crypto.lm2#L14499):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_export_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If this function runs successfully, the non-NULL buffers
  pointed to by `N`, `P`, `Q`, `D`, and `E` are fully
  written, with additional unused space filled leading by
  zero Bytes.

  Possible reasons for returning
  #MBEDTLS_ERR_PLATFORM_FEATURE_UNSUPPORTED:<ul>
  <li>An alternative RSA implementation is in use, which
  stores the key externally, and either cannot or should
  not export it into RAM.</li>
  <li>A SW or HW implementation might not support a certain
  deduction. For example, `P`, `Q` from `N`, `D`,
  and `E` if the former are not part of the
  implementation.</li></ul>
  If the function fails due to an unsupported operation,
  the RSA context stays intact and remains usable.

  note: The length parameters are ignored if the corresponding
  buffer pointers are NULL.

  </details>

  **C implementation:** [rsa.c:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-821)

  Source: [rsa.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-353) · [LMX adapter: crypto.lm2:14467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14467) · [rsa.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-400) · [LMX adapter: crypto.lm2:14467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14467)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e61ac86364298276).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24258)

  This function frees the components of an RSA key.

  **Call shape [`mbedtls_rsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L24258):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free the components of an RSA key

  </details>

  **C implementation:** [rsa.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2868)

  Source: [rsa.c:2865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2865) · [rsa.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1145) · [LMX adapter: crypto.lm2:24252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_784ab9f539691812).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L19849)

  This function generates an RSA keypair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L19849):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_gen_key(input_ctx input_f_rng input_p_rng input_nbits input_exponent)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: mbedtls_rsa_init() must be called before this function,
  to set up the RSA context.

  </details>

  **C implementation:** [rsa.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1045)

  Source: [rsa.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-449) · [LMX adapter: crypto.lm2:19833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19833) · [rsa.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-467) · [LMX adapter: crypto.lm2:19833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19833)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11ee47934a25a9cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23279)

  This function retrieves the length of the RSA modulus in bits.

  **Result:** The length of the RSA modulus in bits.

  **Call shape [`mbedtls_rsa_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23279):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_bitlen(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get length in bits of RSA modulus

  </details>

  **C implementation:** [rsa.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1024)

  Source: [rsa.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1021) · [rsa.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-429) · [LMX adapter: crypto.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_521f27be886869e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23286)

  This function retrieves the length of RSA modulus in Bytes.

  **Result:** The length of the RSA modulus in Bytes.

  **Call shape [`mbedtls_rsa_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L23286):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_len(input_ctx)
  ```

  <a id="worked-capi_9276a00f80261aff"></a>
  **LMX example · `mbedtls_rsa_get_len`**

  Compare the result of `mbedtls_rsa_get_len` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_rsa_get_len(ctx)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Get length in bytes of RSA modulus

  </details>

  **C implementation:** [rsa.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1032)

  Source: [rsa.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1029) · [rsa.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-439) · [LMX adapter: crypto.lm2:23272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9276a00f80261aff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L23261)

  This function retrieves hash identifier of mbedtls_md_type_t type.

  **Result:** Hash identifier of mbedtls_md_type_t type.

  **Call shape [`mbedtls_rsa_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L23261):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_md_alg(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get hash identifier of mbedtls_md_type_t type

  </details>

  **C implementation:** [rsa.c:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1016)

  Source: [rsa.c:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1013) · [rsa.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-189) · [LMX adapter: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2705d6164da1f43).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L23268)

  This function retrieves padding mode of initialized RSA context.

  **Result:** RSA padding mode.

  **Call shape [`mbedtls_rsa_get_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L23268):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_get_padding_mode(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get padding mode of initialized RSA context

  </details>

  **C implementation:** [rsa.c:1008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1008)

  Source: [rsa.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1005) · [rsa.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-178) · [LMX adapter: crypto.lm2:23240](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23240)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_356b179b2b52438d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L19547)

  This function imports a set of core parameters into an RSA context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_rsa_import`](../../docs/core_catalog/bindings/crypto.lm2#L19547):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import(input_ctx input_N input_P input_Q input_D input_E)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function can be called multiple times for successive
  imports, if the parameters are not simultaneously present.

  Any sequence of calls to this function should be followed
  by a call to mbedtls_rsa_complete(), which checks and
  completes the provided information to a ready-for-use
  public or private RSA key.

  note: See mbedtls_rsa_complete() for more information on which
  parameters are necessary to set up a private or public
  RSA key.

  note: The imported parameters are copied and need not be preserved
  for the lifetime of the RSA context being set up.

  </details>

  **C implementation:** [rsa.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-573)

  Source: [rsa.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-200) · [LMX adapter: crypto.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19534) · [rsa.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-229) · [LMX adapter: crypto.lm2:19534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19534)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_81502c84ee19c76a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L19427)

  This function imports core RSA parameters, in raw big-endian binary format, into an RSA context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_rsa_import_raw`](../../docs/core_catalog/bindings/crypto.lm2#L19427):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_import_raw(input_ctx input_N input_N_len input_P input_P_len input_Q input_Q_len input_D input_D_len input_E input_E_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function can be called multiple times for successive
  imports, if the parameters are not simultaneously present.

  Any sequence of calls to this function should be followed
  by a call to mbedtls_rsa_complete(), which checks and
  completes the provided information to a ready-for-use
  public or private RSA key.

  note: See mbedtls_rsa_complete() for more information on which
  parameters are necessary to set up a private or public
  RSA key.

  note: The imported parameters are copied and need not be preserved
  for the lifetime of the RSA context being set up.

  </details>

  **C implementation:** [rsa.c:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-595)

  Source: [rsa.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-234) · [LMX adapter: crypto.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19400) · [rsa.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-268) · [LMX adapter: crypto.lm2:19400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2af0ca13be10bd65).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24264)

  This function initializes an RSA context.

  **Call shape [`mbedtls_rsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L24264):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize an RSA context

  note: This function initializes the padding and the hash
  identifier to respectively #MBEDTLS_RSA_PKCS_V15 and
  #MBEDTLS_MD_NONE. See mbedtls_rsa_set_padding() for more
  information about those parameters.

  </details>

  **C implementation:** [rsa.c:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-954)

  Source: [rsa.c:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-951) · [rsa.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-129) · [LMX adapter: crypto.lm2:24252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfb6897d3b607f5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19773)

  This function performs an RSA operation, then removes the message padding.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_pkcs1_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19773):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is the generic wrapper for performing a PKCS#1 decryption
  operation.

  NULL if `f_rng` doesn't need a context.

  warning: When `ctx`->padding is set to #MBEDTLS_RSA_PKCS_V15,
  mbedtls_rsa_rsaes_pkcs1_v15_decrypt() is called, which is an
  inherently dangerous function (CWE-242). In that case, the
  return value of this function is sensitive, see the
  documentation of mbedtls_rsa_rsaes_pkcs1_v15_decrypt().

  note: The output buffer length `output_max_len` should be
  as large as the size `ctx`->len of `ctx`->N (for example,
  128 Bytes if RSA-1024 is used) to be able to hold an
  arbitrary decrypted message. If it is not large enough to
  hold the decryption of the particular ciphertext provided,
  the function returns `MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.`

  </details>

  **C implementation:** [rsa.c:2139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2139)

  Source: [rsa.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-690) · [LMX adapter: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19751) · [rsa.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-727) · [LMX adapter: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e1d7cac41c49078).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19813)

  This function adds the message padding, then performs an RSA operation.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_pkcs1_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19813):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is the generic wrapper for performing a PKCS#1 encryption
  operation.

  NULL if `f_rng` doesn't need a context argument.

  </details>

  **C implementation:** [rsa.c:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1942)

  Source: [rsa.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-598) · [LMX adapter: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19794) · [rsa.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-621) · [LMX adapter: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1df8b61094a6245).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19499)

  This function performs a public RSA operation and checks the message digest.

  **Result:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_pkcs1_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19499):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the generic wrapper for performing a PKCS#1
  verification.

  hash_id.

  Do an RSA operation and check the message digest

  note: For PKCS#1 v2.1 encoding, see comments on
  mbedtls_rsa_rsassa_pss_verify() about `md_alg` and

  </details>

  **C implementation:** [rsa.c:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2797)

  Source: [rsa.c:2794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2794) · [rsa.h:1000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1000) · [LMX adapter: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8729aba5ad91c020).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L19643)

  This function performs an RSA private key operation.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_private`](../../docs/core_catalog/bindings/crypto.lm2#L19643):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_private(input_ctx input_f_rng input_p_rng input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Blinding is used if and only if a PRNG is provided.

  note: If blinding is used, both the base of exponentiation
  and the exponent are blinded, providing protection
  against some side-channel attacks.

  warning: It is deprecated and a security risk to not provide
  a PRNG here and thereby prevent the use of blinding.
  Future versions of the library may enforce the presence
  of a PRNG.

  </details>

  **C implementation:** [rsa.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1476)

  Source: [rsa.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-563) · [LMX adapter: crypto.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19626) · [rsa.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-592) · [LMX adapter: crypto.lm2:19626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19626)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e7eedb46d7479bd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L19395)

  This function performs an RSA public key operation.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_public`](../../docs/core_catalog/bindings/crypto.lm2#L19395):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_public(input_ctx input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Do an RSA public key operation

  note: This function does not handle message padding.

  note: Make sure to set `input`[0] = 0 or ensure that
  input is smaller than `N.`

  </details>

  **C implementation:** [rsa.c:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1224)

  Source: [rsa.c:1221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1221) · [rsa.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-540) · [LMX adapter: crypto.lm2:19382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_65cd701baf36af32).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19592)

  This function performs a PKCS#1 v2.1 OAEP decryption operation (RSAES-OAEP-DECRYPT).

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsaes_oaep_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19592):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_decrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` doesn't need a context.

  note: The output buffer length `output_max_len` should be
  as large as the size `ctx`->len of `ctx`->N, for
  example, 128 Bytes if RSA-1024 is used, to be able to
  hold an arbitrary decrypted message. If it is not
  large enough to hold the decryption of the particular
  ciphertext provided, the function returns
  #MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.

  </details>

  **C implementation:** [rsa.c:1971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1971)

  Source: [rsa.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-781) · [LMX adapter: crypto.lm2:19566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19566) · [rsa.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-814) · [LMX adapter: crypto.lm2:19566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19566)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b930219bb984af6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19621)

  This function performs a PKCS#1 v2.1 OAEP encryption operation (RSAES-OAEP-ENCRYPT).

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsaes_oaep_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19621):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_oaep_encrypt(input_ctx input_f_rng input_p_rng input_label input_label_len input_ilen input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The output buffer must be as large as the size
  of ctx->N. For example, 128 Bytes if RSA-1024 is used.

  </details>

  **C implementation:** [rsa.c:1816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1816)

  Source: [rsa.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-655) · [LMX adapter: crypto.lm2:19597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19597) · [rsa.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-682) · [LMX adapter: crypto.lm2:19597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19597)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51bc6bb25b0785c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19789)

  This function performs a PKCS#1 v1.5 decryption operation (RSAES-PKCS1-v1_5-DECRYPT).

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsaes_pkcs1_v15_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19789):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_decrypt(input_ctx input_f_rng input_p_rng input_olen input_input input_output input_output_max_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` doesn't need a context.

  warning: This is an inherently dangerous function (CWE-242). Unless
  it is used in a side channel free and safe way,
  the calling code is vulnerable.
  Specifically, callers need to ensure an adversary cannot
  distinguish between success, MBEDTLS_ERR_RSA_INVALID_PADDING
  and MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE. Also, in the latter two
  cases, the values of the output bytes must be ignored, again
  without revealing whether that's the case.

  note: The output buffer length `output_max_len` should be
  as large as the size `ctx`->len of `ctx`->N, for example,
  128 Bytes if RSA-1024 is used, to be able to hold an
  arbitrary decrypted message. If it is not large enough to
  hold the decryption of the particular ciphertext provided,
  the function returns #MBEDTLS_ERR_RSA_OUTPUT_TOO_LARGE.

  </details>

  **C implementation:** [rsa.c:2098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2098)

  Source: [rsa.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-735) · [LMX adapter: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19751) · [rsa.h:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-773) · [LMX adapter: crypto.lm2:19751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc88657cbdc693e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19828)

  This function performs a PKCS#1 v1.5 encryption operation (RSAES-PKCS1-v1_5-ENCRYPT).

  **Result:** `0` on success.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsaes_pkcs1_v15_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L19828):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsaes_pkcs1_v15_encrypt(input_ctx input_f_rng input_p_rng input_ilen input_input input_output)
  ```

  **C implementation:** [rsa.c:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-1888)

  Source: [rsa.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-628) · [LMX adapter: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19794) · [rsa.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-648) · [LMX adapter: crypto.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1631a6a5daef5f35).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19514)

  This function performs a PKCS#1 v1.5 verification operation (RSASSA-PKCS1-v1_5-VERIFY).

  **Result:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pkcs1_v15_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19514):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implementation of the PKCS#1 v2.1 RSASSA-PKCS1-v1_5-VERIFY function

  </details>

  **C implementation:** [rsa.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2730)

  Source: [rsa.c:2727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2727) · [rsa.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1032) · [LMX adapter: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1bd5c95ff7248e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19529)

  This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).

  **Result:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pss_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19529):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify(input_ctx input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Simplified PKCS#1 v2.1 RSASSA-PSS-VERIFY function

  note: The `hash_id` set in `ctx` by calling
  mbedtls_rsa_set_padding() selects the hash used for the
  encoding operation and for the mask generation function
  (MGF1). For more details on the encoding operation and the
  mask generation function, consult  RFC-3447: Public-Key
  Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography
  Specifications . If the `hash_id` set in `ctx` by
  mbedtls_rsa_set_padding() is #MBEDTLS_MD_NONE, the `md_alg`
  parameter is used.

  </details>

  **C implementation:** [rsa.c:2702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2702)

  Source: [rsa.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2699) · [rsa.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1057) · [LMX adapter: crypto.lm2:19481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19481)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e26e409df2eafab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19476)

  This function performs a PKCS#1 v2.1 PSS verification operation (RSASSA-PSS-VERIFY).

  **Result:** `0` if the verify operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pss_verify_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19476):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_verify_ext(input_ctx input_md_alg input_hashlen input_hash input_mgf1_hash_id input_expected_salt_len input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Implementation of the PKCS#1 v2.1 RSASSA-PSS-VERIFY function

  note: The `sig` buffer must be as large as the size
  of `ctx`->N. For example, 128 Bytes if RSA-1024 is used.

  note: The `hash_id` set in `ctx` by mbedtls_rsa_set_padding() is
  ignored.

  </details>

  **C implementation:** [rsa.c:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2585)

  Source: [rsa.c:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2582) · [rsa.h:1092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1092) · [LMX adapter: crypto.lm2:19450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9a47b2ac7bc6a9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10410)

  The RSA checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_rsa_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10410):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [rsa.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2972)

  Source: [rsa.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2969) · [rsa.h:1156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-1156) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aaf2e9530e115465).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L19445)

  This function sets padding for an already initialized RSA context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_RSA_INVALID_PADDING failure:

  **Call shape [`mbedtls_rsa_set_padding`](../../docs/core_catalog/bindings/crypto.lm2#L19445):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_set_padding(input_ctx input_padding input_hash_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_rsa_rsaes_xxx or `mbedtls_rsa_rsassa_xxx`
  functions.

  padding or `hash_id` is invalid.

  Set padding for an existing RSA context

  note: Set padding to #MBEDTLS_RSA_PKCS_V21 for the RSAES-OAEP
  encryption scheme and the RSASSA-PSS signature scheme.

  note: The `hash_id` parameter is ignored when using
  #MBEDTLS_RSA_PKCS_V15 padding.

  note: The choice of padding mode is strictly enforced for private
  key operations, since there might be security concerns in
  mixing padding modes. For public key operations it is
  a default value, which can be overridden by calling specific
  note: The hash selected in `hash_id` is always used for OEAP
  encryption. For PSS signatures, it is always used for
  making signatures, but can be overridden for verifying them.
  If set to #MBEDTLS_MD_NONE, it is always overridden.

  </details>

  **C implementation:** [rsa.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-972)

  Source: [rsa.c:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-969) · [rsa.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-141) · [LMX adapter: crypto.lm2:19432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19432)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e03ff27511647862).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
