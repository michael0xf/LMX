# Key agreement

Key agreement — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Key agreement derives a shared secret from a local private key and a peer public key. Box functions use the peers’ keys for protected messages; beforenm/afternm variants separate shared-state preparation from repeated message operations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2129) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9884) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25605) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-key-exchange"></a>
## Key agreement

### Protected messages between peers

Peer keys and a nonce define the message context; open verifies and decrypts the received result.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Encrypt takes the recipient public key and sender secret key; open takes the sender public key and local secret key. Keypair writes both keys; a seed reproduces the pair. |
| `m`, `mlen`, `c`, `clen` | M is plaintext and c ciphertext; encrypt reads m and writes c, while open reads c and writes m. Lengths are bytes. |
| `n`, `mac`, `k` | N is the nonce for the selected box primitive; detached stores the MAC separately. Beforenm writes shared key k, and afternm reads that prepared key. |

Key/nonce/MAC buffers use their family’s sizes. Low-level padded box/open uses a zero prefix according to ZEROBYTES/BOXZEROBYTES; easy and detached take a message without that prefix.

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3715)

  -- Precomputation interface --

  **Call shape [`crypto_box_curve25519xchacha20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3715):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-41)

  Source: [crypto_box_curve25519xchacha20poly1305.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-94) · [LMX adapter: crypto.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3693) · [crypto_box_curve25519xchacha20poly1305.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-97) · [LMX adapter: crypto.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3693)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_41dcaa3eab80c653).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6662)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6662):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_beforenmbytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-186)

  Source: [crypto_box_curve25519xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2c67e4ab2f235cfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4752)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4752):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-66)

  Source: [crypto_box_curve25519xchacha20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-75) · [LMX adapter: crypto.lm2:4734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4734) · [box_curve25519xchacha20poly1305.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d45aa3c512685a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4811)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4811):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_detached_afternm(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-58)

  Source: [crypto_box_curve25519xchacha20poly1305.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-119) · [LMX adapter: crypto.lm2:4795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4795) · [box_curve25519xchacha20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3d799db22ce972c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4190)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4190):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-101)

  Source: [crypto_box_curve25519xchacha20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-57) · [LMX adapter: crypto.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4161) · [box_curve25519xchacha20poly1305.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_be437771e8fa0d5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4307)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4307):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_easy_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-87)

  Source: [crypto_box_curve25519xchacha20poly1305.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-103) · [LMX adapter: crypto.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4282) · [box_curve25519xchacha20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63030973f7b3de83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8287)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8287):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_keypair(input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-32)

  Source: [crypto_box_curve25519xchacha20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-52) · [LMX adapter: crypto.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8279) · [box_curve25519xchacha20poly1305.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e226c1c08335c0cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6667)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6667):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_macbytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-198)

  Source: [crypto_box_curve25519xchacha20poly1305.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-38) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a7ec65a5ae04e80).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6672)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6672):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-204)

  Source: [crypto_box_curve25519xchacha20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-43) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8ca7ac853c782db8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6677)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6677):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_noncebytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-192)

  Source: [crypto_box_curve25519xchacha20poly1305.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aba21e1f9fc78f1e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3988)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3988):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-123)

  Source: [crypto_box_curve25519xchacha20poly1305.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-85) · [LMX adapter: crypto.lm2:3970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3970) · [box_curve25519xchacha20poly1305.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1e706948ccd5dcc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3930)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_open_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L3930):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_detached_afternm(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-114)

  Source: [crypto_box_curve25519xchacha20poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-128) · [LMX adapter: crypto.lm2:3914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3914) · [box_curve25519xchacha20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2ff4f378d382be1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4237)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4237):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-155)

  Source: [crypto_box_curve25519xchacha20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-66) · [LMX adapter: crypto.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4220) · [box_curve25519xchacha20poly1305.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-155)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2c86433b427f9950).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4476)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_open_easy_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4476):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_open_easy_afternm(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-142)

  Source: [crypto_box_curve25519xchacha20poly1305.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-111) · [LMX adapter: crypto.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4461) · [box_curve25519xchacha20poly1305.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03dd7d2e601bd5bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6682)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6682):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_publickeybytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-174)

  Source: [crypto_box_curve25519xchacha20poly1305.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_33736fcbab0ae76f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4059)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_seal`](../../docs/core_catalog/bindings/crypto.lm2#L4059):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal(input_c input_m input_mlen input_pk)
  ```

  **C implementation:** [box_seal_curve25519xchacha20poly1305.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=en#line-30)

  Source: [crypto_box_curve25519xchacha20poly1305.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-146) · [LMX adapter: crypto.lm2:4048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4048)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_659a4df01dede12b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4570)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_seal_open`](../../docs/core_catalog/bindings/crypto.lm2#L4570):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seal_open(input_m input_c input_clen input_pk input_sk)
  ```

  **C implementation:** [box_seal_curve25519xchacha20poly1305.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=en#line-56)

  Source: [crypto_box_curve25519xchacha20poly1305.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-153) · [LMX adapter: crypto.lm2:4558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a43699e8e2c3c758).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6687)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_sealbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6687):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_sealbytes()
  ```

  **C implementation:** [box_seal_curve25519xchacha20poly1305.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_seal_curve25519xchacha20poly1305.c&lang=en#line-78)

  Source: [crypto_box_curve25519xchacha20poly1305.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-143) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d43b81ae49224387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6692)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6692):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_secretkeybytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-180)

  Source: [crypto_box_curve25519xchacha20poly1305.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7a05c2d4f2428c4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4688)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4688):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-18)

  Source: [crypto_box_curve25519xchacha20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-46) · [LMX adapter: crypto.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4677) · [box_curve25519xchacha20poly1305.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f0918f49e4a3f42c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6697)

  **Call shape [`crypto_box_curve25519xchacha20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6697):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xchacha20poly1305_seedbytes()
  ```

  **C implementation:** [box_curve25519xchacha20poly1305.c:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xchacha20poly1305%2Fbox_curve25519xchacha20poly1305.c&lang=en#line-168)

  Source: [crypto_box_curve25519xchacha20poly1305.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xchacha20poly1305.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b9bdc843978416e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4204)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4204):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305(input_c input_m input_mlen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-72)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-75) · [LMX adapter: crypto.lm2:4161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4161) · [box_curve25519xsalsa20poly1305.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_80fa07e9c5887cac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4319)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4319):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_afternm(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-52)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-93) · [LMX adapter: crypto.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4282) · [box_curve25519xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2d54e27c6bb58565).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3725)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3725):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenm(input_k input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-35)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-57) · [LMX adapter: crypto.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3693) · [box_curve25519xsalsa20poly1305.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3366708b2ccf973a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6702)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_beforenmbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6702):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_beforenmbytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-126)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_40484ea358fb6f45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6708)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6708):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  ```

  <a id="worked-capi_d6adce4a84795977"></a>
  **LMX example · `crypto_box_curve25519xsalsa20poly1305_boxzerobytes`**

  Compare the result of `crypto_box_curve25519xsalsa20poly1305_boxzerobytes` with a threshold of 16, including the boundary.

  ```lm2
  measured :size_t crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_boxzerobytes()
  atLeast16 :int (measured >= 16)
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [box_curve25519xsalsa20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-144)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-62) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434) · [crypto_box_curve25519xsalsa20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-66) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d6adce4a84795977).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8295)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8295):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_keypair(input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-26)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-52) · [LMX adapter: crypto.lm2:8279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8279) · [box_curve25519xsalsa20poly1305.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b97195cdce7d0e58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6713)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6713):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_macbytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-150)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-37) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_28b74d98f44e99ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6718)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6718):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_messagebytes_max()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-156)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-43) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90af8c1dcbe8bebd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6723)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6723):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_noncebytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-132)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0118b0c7ceb0d399).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4251)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4251):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open(input_m input_c input_clen input_n input_pk input_sk)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-91)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-84) · [LMX adapter: crypto.lm2:4220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4220) · [box_curve25519xsalsa20poly1305.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f5b760a9e7fbb651).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4488)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_open_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4488):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_open_afternm(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-62)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-101) · [LMX adapter: crypto.lm2:4461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4461) · [box_curve25519xsalsa20poly1305.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e63569c31022dede).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6728)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6728):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_publickeybytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-114)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a24c0e4da2500fc0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6733)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6733):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_secretkeybytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-120)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ba4499e170d8b35a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4698)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4698):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-12)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-46) · [LMX adapter: crypto.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4677) · [box_curve25519xsalsa20poly1305.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-12)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c231c86d93785601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6738)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6738):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_seedbytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-108)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_488be996e0cb2de9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6743)

  **Call shape [`crypto_box_curve25519xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L6743):**

  ```lm2
  crypto\libsodium\crypto_box_curve25519xsalsa20poly1305_zerobytes()
  ```

  **C implementation:** [box_curve25519xsalsa20poly1305.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_box%2Fcurve25519xsalsa20poly1305%2Fbox_curve25519xsalsa20poly1305.c&lang=en#line-138)

  Source: [crypto_box_curve25519xsalsa20poly1305.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_box_curve25519xsalsa20poly1305.h&lang=en#line-72) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9da792742a5c7c2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Directional session keys

Client and server forms derive separate receive and transmit keys.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk`, `seed` | Keypair writes a public key and secret key; seed_keypair takes a seed for reproducible generation. |
| `client_pk`, `client_sk`, `server_pk`, `server_sk` | Client/server session-key generation takes the local pair and the other side’s public key. |
| `rx`, `tx` | Output receive and transmit keys: client rx matches server tx, and client tx matches server rx. Family size functions return their sizes. |

- [`crypto\crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6189)

  **Call shape [`crypto_kx_client_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6189):**

  ```lm2
  crypto\libsodium\crypto_kx_client_session_keys(input_rx input_tx input_client_pk input_client_sk input_server_pk)
  ```

  **C implementation:** [crypto_kx.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-34)

  Source: [crypto_kx.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-47) · [LMX adapter: crypto.lm2:6175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_71772a08077e8b9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6156)

  **Call shape [`crypto_kx_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6156):**

  ```lm2
  crypto\libsodium\crypto_kx_keypair(input_pk input_sk)
  ```

  **C implementation:** [crypto_kx.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-23)

  Source: [crypto_kx.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7d50767ae7769312).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6338)

  **Call shape [`crypto_kx_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6338):**

  ```lm2
  crypto\libsodium\crypto_kx_primitive()
  ```

  **C implementation:** [crypto_kx.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-140)

  Source: [crypto_kx.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_151cc178675cf2b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Call shape [`crypto_kx_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280):**

  ```lm2
  crypto\libsodium\crypto_kx_publickeybytes()
  ```

  **C implementation:** [crypto_kx.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-116)

  Source: [crypto_kx.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8748a7d48209f00e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Call shape [`crypto_kx_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285):**

  ```lm2
  crypto\libsodium\crypto_kx_secretkeybytes()
  ```

  **C implementation:** [crypto_kx.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-122)

  Source: [crypto_kx.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b776d79e737ce07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6170)

  **Call shape [`crypto_kx_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6170):**

  ```lm2
  crypto\libsodium\crypto_kx_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [crypto_kx.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-13)

  Source: [crypto_kx.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ea00f13feea4d622).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Call shape [`crypto_kx_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290):**

  ```lm2
  crypto\libsodium\crypto_kx_seedbytes()
  ```

  <a id="worked-capi_2e9791bb3578b8af"></a>
  **LMX example · `crypto_kx_seedbytes`**

  How much space does a hexadecimal display of `crypto_kx_seedbytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_kx_seedbytes(), hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_kx.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-128)

  Source: [crypto_kx.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2e9791bb3578b8af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6207)

  **Call shape [`crypto_kx_server_session_keys`](../../docs/core_catalog/bindings/crypto.lm2#L6207):**

  ```lm2
  crypto\libsodium\crypto_kx_server_session_keys(input_rx input_tx input_server_pk input_server_sk input_client_pk)
  ```

  **C implementation:** [crypto_kx.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-75)

  Source: [crypto_kx.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-55) · [LMX adapter: crypto.lm2:6193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cfdebc6301b469e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295)

  **Call shape [`crypto_kx_sessionkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295):**

  ```lm2
  crypto\libsodium\crypto_kx_sessionkeybytes()
  ```

  **C implementation:** [crypto_kx.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kx%2Fcrypto_kx.c&lang=en#line-134)

  Source: [crypto_kx.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kx.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_36e6b0a8f6c1d4d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Shared-secret derivation

The computation uses a local private key and a peer public key; choose group parameters before the exchange.

| Arguments | Purpose and use |
| --- | --- |
| `n`, `p`, `q`, `private_key`, `curve_point` | Scalar multiplication reads scalar n and point p and writes q; Monocypher inverse takes private_key and curve_point and writes blind_salt. |
| `your_secret_key`, `their_public_key`, `raw_shared_secret`, `secret_key`, `public_key`, `pk`, `sk` | X25519 uses 32-byte keys and a raw shared secret. Public_key functions take a secret key and write a public key. |
| `ctx`, `dhm`, `grp`, `grp_id`, `gid`, `side`, `param` | The Mbed TLS DHM/ECDH context and group define agreement parameters; side selects local or peer state when importing a key. |
| `output`, `output_size`, `olen`, `buf`, `blen`, `input`, `ilen`, `p`, `end` | Serialize/read/write handles exchange data with byte lengths; output/olen receives the computed secret. ASN.1 parsing advances p toward end. |
| `f_rng`, `p_rng`, `P`, `G`, `d`, `Q`, `z` | DHM specifies modulus P and generator G; ECDH specifies private scalar d, peer point Q and result z. An RNG is passed with its state. |
| `dest`, `x_size`, `dhmin`, `dhminlen`, `path` | `dest` receives the selected DHM multiprecision value. `x_size` is the generated secret exponent size in bytes. `dhmin`/`dhminlen` supplies encoded DHM parameters and their length; PEM includes the terminating NUL. `path` selects a parameter file. |
| `alg`, `key`, `peer_key`, `peer_key_length`, `output_length` | For PSA, `alg` selects the algorithm, `peer_key` holds the peer public key of `peer_key_length` bytes, and `output_length` receives the secret size. For ECDH, `key` is the Mbed TLS key pair to import. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3738)

  NOTE: Do not use the result of this function directly for key exchange.

  **Call shape [`crypto_scalarmult`](../../docs/core_catalog/bindings/crypto.lm2#L3738):**

  ```lm2
  crypto\libsodium\crypto_scalarmult(input_q input_n input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hash the result with the public keys in order to compute a shared
  secret key: H(q || client_pk || server_pk)

  Or unless this is not an option, use the crypto_kx() API instead.

  </details>

  **C implementation:** [crypto_scalarmult.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=en#line-17)

  Source: [crypto_scalarmult.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-29) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729) · [crypto_scalarmult.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-38) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c4ccb01e98572c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3598)

  **Call shape [`crypto_scalarmult_base`](../../docs/core_catalog/bindings/crypto.lm2#L3598):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_base(input_q input_n)
  ```

  **C implementation:** [crypto_scalarmult.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=en#line-11)

  Source: [crypto_scalarmult.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-26) · [LMX adapter: crypto.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4dbe1b778c7fc29e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7640)

  **Call shape [`crypto_scalarmult_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7640):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_bytes()
  ```

  **C implementation:** [crypto_scalarmult.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=en#line-24)

  Source: [crypto_scalarmult.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-15) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9e9209d0ac8436cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3746)

  NOTE: Do not use the result of this function directly for key exchange.

  **Call shape [`crypto_scalarmult_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3746):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519(input_q input_n input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hash the result with the public keys in order to compute a shared
  secret key: H(q || client_pk || server_pk)

  Or unless this is not an option, use the crypto_kx() API instead.

  </details>

  **C implementation:** [scalarmult_curve25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=en#line-15)

  Source: [crypto_scalarmult_curve25519.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=en#line-20) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729) · [crypto_scalarmult_curve25519.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=en#line-29) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_81ff33abd79bf195).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3604)

  **Call shape [`crypto_scalarmult_curve25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3604):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_base(input_q input_n)
  ```

  **C implementation:** [scalarmult_curve25519.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=en#line-31)

  Source: [crypto_scalarmult_curve25519.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=en#line-34) · [LMX adapter: crypto.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_906ae1f67710f387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7645)

  **Call shape [`crypto_scalarmult_curve25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7645):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_bytes()
  ```

  **C implementation:** [scalarmult_curve25519.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=en#line-38)

  Source: [crypto_scalarmult_curve25519.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=en#line-14) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_03d04b6964d23d99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7650)

  **Call shape [`crypto_scalarmult_curve25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7650):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_curve25519_scalarbytes()
  ```

  **C implementation:** [scalarmult_curve25519.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcurve25519%2Fscalarmult_curve25519.c&lang=en#line-44)

  Source: [crypto_scalarmult_curve25519.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_curve25519.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4107c57c416e135).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6373)

  **Call shape [`crypto_scalarmult_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6373):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_primitive()
  ```

  **C implementation:** [crypto_scalarmult.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=en#line-5)

  Source: [crypto_scalarmult.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-23) · [LMX adapter: crypto.lm2:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_260a04dcca335ace).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L3769)

  NOTE: Do not use the result of this function directly for key exchange.

  **Call shape [`crypto_scalarmult_ristretto255`](../../docs/core_catalog/bindings/crypto.lm2#L3769):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255(input_q input_n input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hash the result with the public keys in order to compute a shared
  secret key: H(q || client_pk || server_pk)

  Or unless this is not an option, use the crypto_kx() API instead.

  </details>

  **C implementation:** [scalarmult_ristretto255_ref10.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=en#line-10)

  Source: [crypto_scalarmult_ristretto255.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=en#line-21) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729) · [crypto_scalarmult_ristretto255.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=en#line-30) · [LMX adapter: crypto.lm2:3729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eb11abe146ab3a3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3622)

  **Call shape [`crypto_scalarmult_ristretto255_base`](../../docs/core_catalog/bindings/crypto.lm2#L3622):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_base(input_q input_n)
  ```

  **C implementation:** [scalarmult_ristretto255_ref10.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=en#line-34)

  Source: [crypto_scalarmult_ristretto255.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=en#line-35) · [LMX adapter: crypto.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b794fc5e2f7d5ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665)

  **Call shape [`crypto_scalarmult_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7665):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_bytes()
  ```

  **C implementation:** [scalarmult_ristretto255_ref10.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=en#line-54)

  Source: [crypto_scalarmult_ristretto255.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=en#line-15) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_33e7500d6061f8f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670)

  **Call shape [`crypto_scalarmult_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7670):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ristretto255_scalarbytes()
  ```

  **C implementation:** [scalarmult_ristretto255_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fristretto255%2Fref10%2Fscalarmult_ristretto255_ref10.c&lang=en#line-60)

  Source: [crypto_scalarmult_ristretto255.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ristretto255.h&lang=en#line-19) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d7da76e9c4f5ec47).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675)

  **Call shape [`crypto_scalarmult_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7675):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_scalarbytes()
  ```

  **C implementation:** [crypto_scalarmult.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fcrypto_scalarmult.c&lang=en#line-30)

  Source: [crypto_scalarmult.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult.h&lang=en#line-19) · [LMX adapter: crypto.lm2:6434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1ca5b40ff9e44101).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26281)

  **Call shape [`crypto_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26281):**

  ```lm2
  crypto\monocypher\crypto_x25519(input_raw_shared_secret input_your_secret_key input_their_public_key)
  ```

  **C implementation:** [monocypher.c:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1578)

  Source: [monocypher.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-194) · [LMX adapter: crypto.lm2:26274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26274)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_fcbcd438516c5b1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:194 (monocypher: crypto_x25519)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-194) · [LMX adapter: crypto.lm2:26274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26274)

  <a id="scenario-monocypher-shared-secret"></a>
  **Derive the same shared secret at both peers**

  Derive X25519 public keys for two fixed secret keys. Each peer combines its own secret key with the other peer’s public key.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherSharedSecret:
      return: int
      run:
          [32]uint8_t: alice bob alicePublic bobPublic left right leftKey rightKey zero
          i :size_t 0
          while: i < 32
              alice[i] := i + 1
              bob[i] := 64 - i
              zero[i] := 0
              i += 1
          crypto\crypto_x25519_public_key(@alicePublic[0] @alice[0])
          crypto\crypto_x25519_public_key(@bobPublic[0] @bob[0])
          crypto\crypto_x25519(@left[0] @alice[0] @bobPublic[0])
          crypto\crypto_x25519(@right[0] @bob[0] @alicePublic[0])
          ok :int (crypto\crypto_verify32(@left[0] @right[0]) = 0 && crypto\crypto_verify32(@left[0] @zero[0]) != 0)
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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-shared-secret.lm3&lang=en&ref=main#line-1)

- [`crypto\crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26216)

  **Call shape [`crypto_x25519_dirty_fast`](../../docs/core_catalog/bindings/crypto.lm2#L26216):**

  ```lm2
  crypto\monocypher\crypto_x25519_dirty_fast(input_pk input_sk)
  ```

  **C implementation:** [monocypher.c:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2558)

  Source: [monocypher.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-212) · [LMX adapter: crypto.lm2:26210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26210)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1016e58fc612ff24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:212 (monocypher: crypto_x25519_dirty_fast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-212) · [LMX adapter: crypto.lm2:26210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26210)

- [`crypto\crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26223)

  "Dirty" versions of x25519_public_key(). Use with crypto_elligator_rev(). Leaks 3 bits of the private key.

  **Call shape [`crypto_x25519_dirty_small`](../../docs/core_catalog/bindings/crypto.lm2#L26223):**

  ```lm2
  crypto\monocypher\crypto_x25519_dirty_small(input_pk input_sk)
  ```

  **C implementation:** [monocypher.c:2477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2477)

  Source: [monocypher.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-208) · [LMX adapter: crypto.lm2:26210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26210) · [monocypher.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-211) · [LMX adapter: crypto.lm2:26210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26210)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_bff702dac6edc445).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:211 (monocypher: crypto_x25519_dirty_small)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-211) · [LMX adapter: crypto.lm2:26210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26210)

- [`crypto\crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26270)

  scalar "division" Used for OPRF. Be aware that exponential blinding is less secure than Diffie-Hellman key exchange.

  **Call shape [`crypto_x25519_inverse`](../../docs/core_catalog/bindings/crypto.lm2#L26270):**

  ```lm2
  crypto\monocypher\crypto_x25519_inverse(input_blind_salt input_private_key input_curve_point)
  ```

  **C implementation:** [monocypher.c:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2822)

  Source: [monocypher.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-201) · [LMX adapter: crypto.lm2:26261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26261) · [monocypher.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-204) · [LMX adapter: crypto.lm2:26261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26261)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9b94762901977381).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:204 (monocypher: crypto_x25519_inverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-204) · [LMX adapter: crypto.lm2:26261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26261)

- [`crypto\crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26245)

  Key exchange (X-25519) ----------------------

  **Call shape [`crypto_x25519_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L26245):**

  ```lm2
  crypto\monocypher\crypto_x25519_public_key(input_public_key input_secret_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Shared secrets are not quite random.
  Hash them to derive an actual shared key.

  </details>

  **C implementation:** [monocypher.c:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1589)

  Source: [monocypher.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-187) · [LMX adapter: crypto.lm2:26238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26238) · [monocypher.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-192) · [LMX adapter: crypto.lm2:26238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26238)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_ed05323c05397ef7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Curve25519](https://en.wikipedia.org/wiki/Curve25519) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:192 (monocypher: crypto_x25519_public_key)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-192) · [LMX adapter: crypto.lm2:26238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26238)

- [`crypto\mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15354)

  This function derives and exports the shared secret (G^Y)^X mod `P.`

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15354):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_calc_secret(input_ctx input_output input_output_size input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  f_rng argument.

  NULL if `f_rng` doesn't need a context parameter.

  note: If `f_rng` is not `NULL`, it is used to blind the input as
  a countermeasure against timing attacks. Blinding is used
  only if our private key `X` is re-used, and not used
  otherwise. We recommend always passing a non-NULL

  </details>

  **C implementation:** [dhm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-393)

  Source: [dhm.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-256) · [LMX adapter: crypto.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15334) · [dhm.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-282) · [LMX adapter: crypto.lm2:15334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e74bea513a26805d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21950)

  This function frees and clears the components of a DHM context.

  **Call shape [`mbedtls_dhm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21950):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free the components of a DHM key

  </details>

  **C implementation:** [dhm.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-446)

  Source: [dhm.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-443) · [dhm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-323) · [LMX adapter: crypto.lm2:21944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4150a3f29ff2ca5b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21241)

  This function returns the size of the prime modulus in bits.

  **Result:** The size of the prime modulus in bits,
  i.e. the number n such that 2^(n-1) <= P < 2^n.

  **Call shape [`mbedtls_dhm_get_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L21241):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_bitlen(input_ctx)
  ```

  **C implementation:** [dhm.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-104)

  Source: [dhm.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-287) · [LMX adapter: crypto.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21234) · [dhm.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-295) · [LMX adapter: crypto.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29eb9ccde53fa04a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21248)

  This function returns the size of the prime modulus in bytes.

  **Result:** The size of the prime modulus in bytes,
  i.e. the number n such that 2^(8*(n-1)) <= P < 2^(8*n).

  **Call shape [`mbedtls_dhm_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21248):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_len(input_ctx)
  ```

  <a id="worked-capi_2638bc299427e9e9"></a>
  **LMX example · `mbedtls_dhm_get_len`**

  Compare the result of `mbedtls_dhm_get_len` with a reference value `expected` of the same type.

  ```lm2
  observed :size_t crypto\mbedtls\mbedtls_dhm_get_len(ctx)
  matches :int (observed = expected)
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [dhm.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-109)

  Source: [dhm.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-297) · [LMX adapter: crypto.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21234) · [dhm.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-305) · [LMX adapter: crypto.lm2:21234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21234)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2638bc299427e9e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L12265)

  This function copies a parameter of a DHM key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_DHM_BAD_INPUT_DATA if `param` is invalid.
  An `MBEDTLS_ERR_MPI_XXX` error code if the copy fails.

  **Call shape [`mbedtls_dhm_get_value`](../../docs/core_catalog/bindings/crypto.lm2#L12265):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_get_value(input_ctx input_param input_dest)
  ```

  **C implementation:** [dhm.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-114)

  Source: [dhm.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-307) · [LMX adapter: crypto.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12253) · [dhm.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-319) · [LMX adapter: crypto.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cffe5b006fa3aff3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21956)

  This function initializes the DHM context.

  **Call shape [`mbedtls_dhm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21956):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_init(input_ctx)
  ```

  **C implementation:** [dhm.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-99)

  Source: [dhm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-119) · [LMX adapter: crypto.lm2:21944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21944) · [dhm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-124) · [LMX adapter: crypto.lm2:21944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b63c0c380273ab07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15269)

  This function generates a DHM key pair and exports its public part together with the DHM parameters in the format used in a TLS ServerKeyExchange handshake message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15269):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_make_params(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` doesn't need a context parameter.

  note: This function assumes that the DHM parameters `ctx`->P
  and `ctx`->G have already been properly set. For that, use
  mbedtls_dhm_set_group() below in conjunction with
  mbedtls_mpi_read_binary() and mbedtls_mpi_read_string().

  note: In a TLS handshake, this is the how the server generates
  and exports its DHM key material.

  </details>

  **C implementation:** [dhm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-224)

  Source: [dhm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-152) · [LMX adapter: crypto.lm2:15246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15246) · [dhm.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-184) · [LMX adapter: crypto.lm2:15246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_64ff9a5aa4ed23eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15294)

  This function creates a DHM key pair and exports the raw public key in big-endian format.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15294):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_make_public(input_ctx input_x_size input_output input_olen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The destination buffer is always fully written
  so as to contain a big-endian representation of G^X mod P.
  If it is larger than `ctx`->len, it is padded accordingly
  with zero-bytes at the beginning.

  </details>

  **C implementation:** [dhm.c:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-309)

  Source: [dhm.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-227) · [LMX adapter: crypto.lm2:15274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15274) · [dhm.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-251) · [LMX adapter: crypto.lm2:15274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c729e349bc4d3a09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L15241)

  This function parses DHM parameters in PEM or DER format.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` or `MBEDTLS_ERR_PEM_XXX` error
  code on failure.

  **Call shape [`mbedtls_dhm_parse_dhm`](../../docs/core_catalog/bindings/crypto.lm2#L15241):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_parse_dhm(input_dhm input_dhmin input_dhminlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse DHM parameters

  </details>

  **C implementation:** [dhm.c:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-470)

  Source: [dhm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-467) · [dhm.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-334) · [LMX adapter: crypto.lm2:15230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ca194a05a3571706).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L15208)

  This function loads and parses DHM parameters from a file.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` or `MBEDTLS_ERR_PEM_XXX`
  error code on failure.

  **Call shape [`mbedtls_dhm_parse_dhmfile`](../../docs/core_catalog/bindings/crypto.lm2#L15208):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_parse_dhmfile(input_dhm input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Load and parse DHM parameters

  </details>

  **C implementation:** [dhm.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-615)

  Source: [dhm.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-612) · [dhm.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-352) · [LMX adapter: crypto.lm2:15199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d8681b7abe988ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15329)

  This function parses the DHM parameters in a TLS ServerKeyExchange handshake message (DHM modulus, generator, and public key).

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15329):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_read_params(input_ctx input_p input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse the ServerKeyExchange parameters

  note: In a TLS handshake, this is the how the client
  sets up its DHM context from the server's public
  DHM key material.

  </details>

  **C implementation:** [dhm.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-147)

  Source: [dhm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-144) · [dhm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-126) · [LMX adapter: crypto.lm2:15314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15314)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e60ad086d4ab218).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15226)

  This function imports the raw public value of the peer.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15226):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_read_public(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Import the peer's public value G^Y

  note: In a TLS handshake, this is the how the server imports
  the Client's public DHM key.

  </details>

  **C implementation:** [dhm.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-290)

  Source: [dhm.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-287) · [dhm.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-208) · [LMX adapter: crypto.lm2:15213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32fbaee02b6b64c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10106)

  The DMH checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_dhm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10106):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [dhm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-666)

  Source: [dhm.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-663) · [dhm.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-370) · [LMX adapter: crypto.lm2:10043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10043)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_58e3839c231bff56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L15309)

  This function sets the prime modulus and generator.

  **Result:** `0` if successful.
  An `MBEDTLS_ERR_DHM_XXX` error code on failure.

  **Call shape [`mbedtls_dhm_set_group`](../../docs/core_catalog/bindings/crypto.lm2#L15309):**

  ```lm2
  crypto\mbedtls\mbedtls_dhm_set_group(input_ctx input_P input_G)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set prime modulus and generator

  note: This function can be used to set `ctx`->P, `ctx`->G
  in preparation for mbedtls_dhm_make_params().

  </details>

  **C implementation:** [dhm.c:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-273)

  Source: [dhm.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdhm.c&lang=en#line-270) · [dhm.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdhm.h&lang=en#line-189) · [LMX adapter: crypto.lm2:15299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_901c14c73b41455c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15448)

  This function derives and exports the shared secret.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Upstream usage excerpt:**

  ```c
   * Calculate secrets
   */
  mbedtls_printf("  . Calculate secrets...");
  fflush(stdout);

  ret = mbedtls_ecdh_calc_secret(&ctx_cli, &cli_olen, secret_cli,
                                 sizeof(secret_cli),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_calc_secret returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_calc_secret`](../../docs/core_catalog/bindings/crypto.lm2#L15448):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_calc_secret(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the last function used by both TLS client
  and servers.

  note: If `f_rng` is not NULL, it is used to implement
  countermeasures against side-channel attacks.
  For more information, see mbedtls_ecp_mul().

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-667)

  Source: [ecdh.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-400) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427) · [ecdh.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-430) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_14b251e8ddaccc1e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10273)

  Check whether a given group can be used for ECDH.

  **Result:** `1` if the group can be used, `0` otherwise

  **Call shape [`mbedtls_ecdh_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10273):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_can_do(input_gid)
  ```

  **C implementation:** [ecdh.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-39)

  Source: [ecdh.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-157) · [LMX adapter: crypto.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10266) · [ecdh.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-164) · [LMX adapter: crypto.lm2:10266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_582cf1f3dee3d645).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L16055)

  This function computes the shared secret.

  **Result:** `0` on success.
  Another `MBEDTLS_ERR_ECP_XXX` or

  **Call shape [`mbedtls_ecdh_compute_shared`](../../docs/core_catalog/bindings/crypto.lm2#L16055):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_compute_shared(input_grp input_z input_Q input_d input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function performs the second of two core computations
  implemented during the ECDH key exchange. The first core
  computation is performed by mbedtls_ecdh_gen_public().

  NULL if `f_rng` is `NULL` or doesn't need a
  context argument.

  MBEDTLS_MPI_XXX error code on failure.

  see: ecp.h

  note: If `f_rng` is not NULL, it is used to implement
  countermeasures against side-channel attacks.
  For more information, see mbedtls_ecp_mul().

  </details>

  **C implementation:** [ecdh.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-124)

  Source: [ecdh.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-195) · [LMX adapter: crypto.lm2:16037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16037) · [ecdh.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-226) · [LMX adapter: crypto.lm2:16037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e25ab38ec7f7425e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L21977)

  This function enables restartable EC computations for this context. (Default: disabled.)

  **Call shape [`mbedtls_ecdh_enable_restart`](../../docs/core_catalog/bindings/crypto.lm2#L21977):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_enable_restart(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Enable restartable operations for context

  see: `mbedtls_ecp_set_max_ops`()

  note: It is not possible to safely disable restartable
  computations once enabled, except by free-ing the context,
  which cancels possible in-progress operations.

  </details>

  **C implementation:** [ecdh.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-233)

  Source: [ecdh.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-230) · [ecdh.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-436) · [LMX adapter: crypto.lm2:21972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc8592c6ead0a671).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L21984)

  This function frees a context.

  **Upstream usage excerpt:**

  ```c

      exit_code = MBEDTLS_EXIT_SUCCESS;

  exit:

      mbedtls_ecdh_free(&ctx_srv);
      mbedtls_ecdh_free(&ctx_cli);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_ECDH_C && MBEDTLS_ECP_DP_CURVE25519_ENABLED &&
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_free`](../../docs/core_catalog/bindings/crypto.lm2#L21984):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [ecdh.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-242)

  Source: [ecdh.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-239) · [ecdh.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-257) · [LMX adapter: crypto.lm2:21972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5f8f34bb3228620f).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L16076)

  This function generates an ECDH keypair on an elliptic curve.

  **Result:** `0` on success.
  Another `MBEDTLS_ERR_ECP_XXX` or

  **Call shape [`mbedtls_ecdh_gen_public`](../../docs/core_catalog/bindings/crypto.lm2#L16076):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_gen_public(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function performs the first of two core computations
  implemented during the ECDH key exchange. The second core
  computation is performed by mbedtls_ecdh_compute_shared().

  NULL in case `f_rng` doesn't need a context argument.

  MBEDTLS_MPI_XXX error code on failure.

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-81)

  Source: [ecdh.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-166) · [LMX adapter: crypto.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16060) · [ecdh.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-191) · [LMX adapter: crypto.lm2:16060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16060)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_563e67105ec47fa3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L21968)

  Return the ECP group for provided context.

  **Result:** The `mbedtls_ecp_group_id` of the context.

  **Call shape [`mbedtls_ecdh_get_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L21968):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_get_grp_id(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: To access group specific fields, users should use
  `mbedtls_ecp_curve_info_from_grp_id` or
  `mbedtls_ecp_group_load` on the extracted `group_id`.

  </details>

  **C implementation:** [ecdh.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-147)

  Source: [ecdh.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-144) · [LMX adapter: crypto.lm2:21961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21961) · [ecdh.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-155) · [LMX adapter: crypto.lm2:21961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21961)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_39acbbee270091b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L15422)

  This function sets up an ECDH context from an EC key.

  **Result:** `0` on success.
  Another `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Call shape [`mbedtls_ecdh_get_params`](../../docs/core_catalog/bindings/crypto.lm2#L15422):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_get_params(input_ctx input_key input_side)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is used by clients and servers in place of the
  ServerKeyExchange for static ECDH, and imports ECDH
  parameters from the EC key information of a certificate.

  Get parameters from a keypair

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-445)

  Source: [ecdh.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-442) · [ecdh.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-324) · [LMX adapter: crypto.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9367fcc276d43c0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L21990)

  This function initializes an ECDH context.

  **Upstream usage excerpt:**

  ```c
  const unsigned char *p_cli_to_srv = cli_to_srv;

  ((void) argc);
  ((void) argv);

  mbedtls_ecdh_init(&ctx_cli);
  mbedtls_ecdh_init(&ctx_srv);
  mbedtls_ctr_drbg_init(&ctr_drbg);

  /*
   * Initialize random number generation
   */
  mbedtls_printf("  . Seed the random number generator...");
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_init`](../../docs/core_catalog/bindings/crypto.lm2#L21990):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ecdh.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-159)

  Source: [ecdh.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-156) · [ecdh.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-231) · [LMX adapter: crypto.lm2:21972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_66f46bf339fab42f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15463)

  This function generates an EC key pair and exports its in the format used in a TLS ServerKeyExchange handshake message.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Upstream usage excerpt:**

  ```c
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_setup returned %d\n", ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_params(&ctx_cli, &cli_olen, cli_to_srv,
                                 sizeof(cli_to_srv),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_make_params returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_make_params`](../../docs/core_catalog/bindings/crypto.lm2#L15463):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_make_params(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the second function used by a TLS server for ECDHE
  ciphersuites. (It is called after mbedtls_ecdh_setup().)

  NULL in case `f_rng` doesn't need a context argument.

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-337)

  Source: [ecdh.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-266) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427) · [ecdh.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-291) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b107838cfcb980e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15477)

  This function generates a public key and exports it as a TLS ClientKeyExchange payload.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Upstream usage excerpt:**

  ```c
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_params returned %d\n",
                     ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_public(&ctx_srv, &srv_olen, srv_to_cli,
                                 sizeof(srv_to_cli),
                                 mbedtls_ctr_drbg_random, &ctr_drbg);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_make_public returned %d\n",
                     ret);
      goto exit;
  }
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_make_public`](../../docs/core_catalog/bindings/crypto.lm2#L15477):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_make_public(input_ctx input_olen input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the second function used by a TLS client for ECDH(E)
  ciphersuites.

  NULL in case `f_rng` doesn't need a context argument.

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-537)

  Source: [ecdh.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-347) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427) · [ecdh.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-373) · [LMX adapter: crypto.lm2:15427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dc4b62ebccfc4c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15373)

  This function parses the ECDHE parameters in a TLS ServerKeyExchange handshake message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Upstream usage excerpt:**

  ```c
   * Server: initialize context and generate keypair
   */
  mbedtls_printf("  . Server: read params, generate public key...");
  fflush(stdout);

  ret = mbedtls_ecdh_read_params(&ctx_srv, &p_cli_to_srv,
                                 p_cli_to_srv + sizeof(cli_to_srv));
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_params returned %d\n",
                     ret);
      goto exit;
  }

  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_read_params`](../../docs/core_catalog/bindings/crypto.lm2#L15373):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_read_params(input_ctx input_buf input_end)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read the ServerKeyExchange parameters (RFC 4492)
  struct {
  ECParameters    curve_params;
  ECPoint         public;
  } ServerECDHParams;

  note: In a TLS handshake, this is the how the client
  sets up its ECDHE context from the server's public
  ECDHE key material.

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-385)

  Source: [ecdh.c:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-378) · [ecdh.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-296) · [LMX adapter: crypto.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fb2140df2921c02b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15391)

  This function parses and processes the ECDHE payload of a TLS ClientKeyExchange message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` error code on failure.

  **Upstream usage excerpt:**

  ```c
   * Client: read public key
   */
  mbedtls_printf("  . Client: read public key...");
  fflush(stdout);

  ret = mbedtls_ecdh_read_public(&ctx_cli, srv_to_cli,
                                 sizeof(srv_to_cli));
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_read_public returned %d\n",
                     ret);
      goto exit;
  }

  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_read_public`](../../docs/core_catalog/bindings/crypto.lm2#L15391):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_read_public(input_ctx input_buf input_blen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the third function used by a TLS server for ECDH(E)
  ciphersuites. (It is called after mbedtls_ecdh_setup() and
  mbedtls_ecdh_make_params().)

  Parse and import the client's public value

  see: ecp.h

  </details>

  **C implementation:** [ecdh.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-589)

  Source: [ecdh.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-586) · [ecdh.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-378) · [LMX adapter: crypto.lm2:15378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e5a70c8e6e17be6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15405)

  This function sets up the ECDH context with the information given.

  **Result:** `0` on success.

  **Upstream usage excerpt:**

  ```c
   * Client: initialize context and generate keypair
   */
  mbedtls_printf("  . Set up client context, generate EC key pair...");
  fflush(stdout);

  ret = mbedtls_ecdh_setup(&ctx_cli, MBEDTLS_ECP_DP_CURVE25519);
  if (ret != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdh_setup returned %d\n", ret);
      goto exit;
  }

  ret = mbedtls_ecdh_make_params(&ctx_cli, &cli_olen, cli_to_srv,
                                 sizeof(cli_to_srv),
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdh_setup`](../../docs/core_catalog/bindings/crypto.lm2#L15405):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdh_setup(input_ctx input_grp_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called after mbedtls_ecdh_init() but
  before mbedtls_ecdh_make_params(). There is no need to call
  this function before mbedtls_ecdh_read_params().

  This is the first function used by a TLS server for ECDHE
  ciphersuites.

  Setup context

  </details>

  **C implementation:** [ecdh.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-193)

  Source: [ecdh.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdh.c&lang=en#line-190) · [ecdh.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdh.h&lang=en#line-238) · [LMX adapter: crypto.lm2:15396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d99a70451a69ccac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L11768)

  Perform a key agreement and return the raw shared secret.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_raw_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L11768):**

  ```lm2
  crypto\mbedtls\psa_raw_key_agreement(input_alg input_private_key input_peer_key input_peer_key_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alg is not a key agreement algorithm, or
  private_key is not compatible with `alg`,
  or `peer_key` is not valid for `alg` or not compatible with
  private_key.
  output_size is too small
  alg is not a supported key agreement algorithm.

  warning: The raw result of a key agreement algorithm such as finite-field
  Diffie-Hellman or elliptic curve Diffie-Hellman has biases and should
  not be used directly as key material. It should instead be passed as
  input to a key derivation algorithm. To chain a key agreement with
  a key derivation, use psa_key_derivation_key_agreement() and other
  functions from the key derivation interface.

  </details>

  **C implementation:** [psa_crypto.c:7899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-7899)

  Source: [crypto.h:4108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4108) · [LMX adapter: crypto.lm2:11740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11740) · [crypto.h:4158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4158) · [LMX adapter: crypto.lm2:11740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11740)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ebc04b77f0e46f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
