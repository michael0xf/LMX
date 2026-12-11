# Passwords and key derivation

Passwords and key derivation — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A password-based derivation uses a salt and explicit memory and time costs. Verify a stored password-hash representation with its matching verification function. A KDF from an existing key serves a separate purpose: deriving keys for distinct contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-passwords"></a>
## Passwords and key derivation

### Password hashing and verification

Choose a salt and computation costs; verify a stored string representation using the parameters it contains.

| Arguments | Purpose and use |
| --- | --- |
| `pass`, `passLen`, `passwd`, `passwdlen` | Password and its byte length; a terminating NUL is excluded from the length. |
| `salt`, `saltLen`, `iterations`, `opslimit`, `memlimit`, `alg` | Retain the salt and parameters to repeat the computation. Iterations/opslimit control work, memlimit is memory bytes, and alg selects a password-hash variant. |
| `out`, `outlen`, `str` | Out receives outlen derived-key bytes. Str receives an encoded hash or supplies a stored hash to verify/needs_rehash. |
| APR: `key`, `ivSize`, `type`, `mode`, `doPad`, `f`, `p` | Passphrase creates a key in pool p using crypto context f; type/mode/doPad select the cipher and padding. IvSize receives the required IV length. |

- [`crypto\crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L275)

  Create a key from the given passphrase. By default, the PBKDF2 algorithm is used to generate the key from the passphrase. It is expected that the same pass phrase will generate the same key, regardless of the backend crypto platform used. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

  **Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
  error occurred while generating the key. APR_ENOCIPHER if the type or mode
  is not supported by the particular backend. APR_EKEYTYPE if the key type is
  not known. APR_EPADDING if padding was requested but is not supported.
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L275):**

  ```lm2
  crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
  *key is not NULL, *key must point at a previously created structure.
  deprecated: Replaced by apr_crypto_key().

  </details>

  **C implementation:** [apr_crypto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-477)

  Source: [apr_crypto.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L316) · [apr_crypto.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_67da53c606587b9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L6541)

  With this function, do not forget to store all parameters, including the algorithm identifier in order to produce deterministic output. The crypto_pwhash_* definitions, including crypto_pwhash_ALG_DEFAULT, may change.

  **Call shape [`crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L6541):**

  ```lm2
  crypto\libsodium\crypto_pwhash(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **C implementation:** [crypto_pwhash.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-129)

  Source: [crypto_pwhash.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L97) · [crypto_pwhash.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e0d22a24ca60e8b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L7107)

  **Call shape [`crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L7107):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_default()
  ```

  **C implementation:** [crypto_pwhash.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-21)

  Source: [crypto_pwhash.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_462ebf0d292edb79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8181)

  **Call shape [`crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8181):**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_max()
  ```

  **C implementation:** [crypto_pwhash.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-33)

  Source: [crypto_pwhash.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_641ab7449bbc48b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8186)

  **Call shape [`crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8186):**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_min()
  ```

  **C implementation:** [crypto_pwhash.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-27)

  Source: [crypto_pwhash.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e47bc0e0fd235559).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8191)

  **Call shape [`crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8191):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_interactive()
  ```

  **C implementation:** [crypto_pwhash.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-99)

  Source: [crypto_pwhash.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b47549ead5916342).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8196)

  **Call shape [`crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8196):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_max()
  ```

  **C implementation:** [crypto_pwhash.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-87)

  Source: [crypto_pwhash.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3edc9818b711d4cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8201)

  **Call shape [`crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8201):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_min()
  ```

  **C implementation:** [crypto_pwhash.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-81)

  Source: [crypto_pwhash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b3683bb6ef66d78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8206)

  **Call shape [`crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8206):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_moderate()
  ```

  **C implementation:** [crypto_pwhash.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-111)

  Source: [crypto_pwhash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_01ab61afd90aaba5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8211)

  **Call shape [`crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8211):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_sensitive()
  ```

  **C implementation:** [crypto_pwhash.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-123)

  Source: [crypto_pwhash.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8aa12e6db681b50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8216)

  **Call shape [`crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8216):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_interactive()
  ```

  **C implementation:** [crypto_pwhash.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-93)

  Source: [crypto_pwhash.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_488a42e56b223b3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8221)

  **Call shape [`crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8221):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_max()
  ```

  **C implementation:** [crypto_pwhash.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-75)

  Source: [crypto_pwhash.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7fdbd2235227aa1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8226)

  **Call shape [`crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8226):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_min()
  ```

  **C implementation:** [crypto_pwhash.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-69)

  Source: [crypto_pwhash.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54aad7121a08a62f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8231)

  **Call shape [`crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8231):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_moderate()
  ```

  **C implementation:** [crypto_pwhash.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-105)

  Source: [crypto_pwhash.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48238ae2fec5fc08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8236)

  **Call shape [`crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8236):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_sensitive()
  ```

  **C implementation:** [crypto_pwhash.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-117)

  Source: [crypto_pwhash.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a71ed2656325badf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8241)

  **Call shape [`crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8241):**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_max()
  ```

  **C implementation:** [crypto_pwhash.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-45)

  Source: [crypto_pwhash.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b7f91844ec94b70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8246)

  **Call shape [`crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8246):**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_min()
  ```

  **C implementation:** [crypto_pwhash.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-39)

  Source: [crypto_pwhash.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed350b5cba3a1a2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7049)

  **Call shape [`crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7049):**

  ```lm2
  crypto\libsodium\crypto_pwhash_primitive()
  ```

  **C implementation:** [crypto_pwhash.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-210)

  Source: [crypto_pwhash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_71608ed385645ed9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8251)

  **Call shape [`crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8251):**

  ```lm2
  crypto\libsodium\crypto_pwhash_saltbytes()
  ```

  **C implementation:** [crypto_pwhash.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-51)

  Source: [crypto_pwhash.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b0f4f2b473dc68f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L2899)

  The output string already includes all the required parameters, including the algorithm identifier. The string is all that has to be stored in order to verify a password.

  **Call shape [`crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L2899):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **C implementation:** [crypto_pwhash.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-148)

  Source: [crypto_pwhash.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L110) · [crypto_pwhash.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa4a2d7eb34af807).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L2879)

  **Call shape [`crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L2879):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_alg(input_out input_passwd input_passwdlen input_opslimit input_memlimit input_alg)
  ```

  **C implementation:** [crypto_pwhash.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-157)

  Source: [crypto_pwhash.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c3d97821a6b58b39).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3058)

  **Call shape [`crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3058):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **C implementation:** [crypto_pwhash.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-193)

  Source: [crypto_pwhash.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5450c06c674d3172).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3023)

  **Call shape [`crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3023):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_verify(input_str input_passwd input_passwdlen)
  ```

  **C implementation:** [crypto_pwhash.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-175)

  Source: [crypto_pwhash.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6ecd6e766b26d4b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326)

  **Call shape [`crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326):**

  ```lm2
  crypto\libsodium\crypto_pwhash_strbytes()
  ```

  <a id="worked-capi_efefb980a5ccbc1a"></a>
  **LMX example · `crypto_pwhash_strbytes`**

  Compare the result of `crypto_pwhash_strbytes` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured crypto\libsodium\crypto_pwhash_strbytes()
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [crypto_pwhash.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-57)

  Source: [crypto_pwhash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_efefb980a5ccbc1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7059)

  **Call shape [`crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7059):**

  ```lm2
  crypto\libsodium\crypto_pwhash_strprefix()
  ```

  **C implementation:** [crypto_pwhash.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-63)

  Source: [crypto_pwhash.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dafc0c6063816ab1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Argon2

Inputs include the password, salt, and memory and computation parameters of the selected Argon2 variant.

| Arguments | Purpose and use |
| --- | --- |
| Monocypher: `inputs`, `extras` | Inputs contains pass/salt and their sizes; extras contains an optional key and additional data with sizes. Crypto_argon2_no_extras supplies empty extras. |
| `config`, `work_area` | Config selects Argon2d/i/id, nb_blocks, nb_passes and nb_lanes. Nb_blocks ≥ 8 × nb_lanes and nb_passes ≥ 1; work_area holds nb_blocks blocks of 1024 bytes. |
| Libsodium: `passwd`, `passwdlen`, `salt`, `opslimit`, `memlimit`, `alg` | The password has a byte length; opslimit and memlimit set computational cost and memory bytes. Alg selects the Argon2 variant. |
| `hash`, `hash_size`, `out`, `outlen`, `str` | Hash/out receives a binary result of the specified length; str is used for an encoded password hash and verification. |

- [`crypto\crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L27627)

  **Call shape [`crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L27627):**

  ```lm2
  crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
  ```

  **C implementation:** [monocypher.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-749)

  Source: [monocypher.h:181](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_008a874a61beec3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_argon2](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

- [`crypto\crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L7097)

  **Call shape [`crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L7097):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2i13()
  ```

  **C implementation:** [crypto_pwhash.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-9)

  Source: [crypto_pwhash.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dcc24781dac94f5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L7102)

  **Call shape [`crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L7102):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2id13()
  ```

  **C implementation:** [crypto_pwhash.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=en#line-15)

  Source: [crypto_pwhash.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c60a76e3863a31bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L6553)

  **Call shape [`crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L6553):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **C implementation:** [pwhash_argon2i.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-140)

  Source: [crypto_pwhash_argon2i.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1b3b04342955c580).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L7112)

  **Call shape [`crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L7112):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_alg_argon2i13()
  ```

  **C implementation:** [pwhash_argon2i.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-22)

  Source: [crypto_pwhash_argon2i.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_395acf7fa0fb036a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8021)

  **Call shape [`crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8021):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_max()
  ```

  **C implementation:** [pwhash_argon2i.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-35)

  Source: [crypto_pwhash_argon2i.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8598a375b1ee9722).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8026)

  **Call shape [`crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8026):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_min()
  ```

  **C implementation:** [pwhash_argon2i.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-28)

  Source: [crypto_pwhash_argon2i.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7227bc505a5cf7ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8031)

  **Call shape [`crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8031):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_interactive()
  ```

  **C implementation:** [pwhash_argon2i.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-110)

  Source: [crypto_pwhash_argon2i.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_583a4c9aae5d55e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8036)

  **Call shape [`crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8036):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_max()
  ```

  **C implementation:** [pwhash_argon2i.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-97)

  Source: [crypto_pwhash_argon2i.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_07be4f3a23c0f9c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8041)

  **Call shape [`crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8041):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_min()
  ```

  **C implementation:** [pwhash_argon2i.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-90)

  Source: [crypto_pwhash_argon2i.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4a746d5b651c5a43).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8046)

  **Call shape [`crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8046):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_moderate()
  ```

  **C implementation:** [pwhash_argon2i.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-122)

  Source: [crypto_pwhash_argon2i.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f155883aac27aa83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8051)

  **Call shape [`crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8051):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_sensitive()
  ```

  **C implementation:** [pwhash_argon2i.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-134)

  Source: [crypto_pwhash_argon2i.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_911838eb5a2a225c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8056)

  **Call shape [`crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8056):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_interactive()
  ```

  **C implementation:** [pwhash_argon2i.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-104)

  Source: [crypto_pwhash_argon2i.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ad31b8bd742c2dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8061)

  **Call shape [`crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8061):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_max()
  ```

  **C implementation:** [pwhash_argon2i.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-83)

  Source: [crypto_pwhash_argon2i.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_697526603beb562f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8066)

  **Call shape [`crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8066):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_min()
  ```

  **C implementation:** [pwhash_argon2i.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-76)

  Source: [crypto_pwhash_argon2i.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3150234ac34f0b9e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8071)

  **Call shape [`crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8071):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_moderate()
  ```

  **C implementation:** [pwhash_argon2i.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-116)

  Source: [crypto_pwhash_argon2i.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8745c2ce5ff3be4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8076)

  **Call shape [`crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8076):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_sensitive()
  ```

  **C implementation:** [pwhash_argon2i.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-128)

  Source: [crypto_pwhash_argon2i.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_da3e16fdd06cc600).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8081)

  **Call shape [`crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8081):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_max()
  ```

  **C implementation:** [pwhash_argon2i.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-49)

  Source: [crypto_pwhash_argon2i.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3253e273c3409d40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8086)

  **Call shape [`crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8086):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_min()
  ```

  **C implementation:** [pwhash_argon2i.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-42)

  Source: [crypto_pwhash_argon2i.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9defaa42f57fe75b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8091)

  **Call shape [`crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8091):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_saltbytes()
  ```

  **C implementation:** [pwhash_argon2i.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-56)

  Source: [crypto_pwhash_argon2i.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21ea4b56c1dff81d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L2917)

  **Call shape [`crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L2917):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_argon2i.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-186)

  Source: [crypto_pwhash_argon2i.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e45c94511910ca69).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3037)

  **Call shape [`crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3037):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_argon2i.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-283)

  Source: [crypto_pwhash_argon2i.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_554bb3b02d59ee3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3002)

  **Call shape [`crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3002):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_verify(input_str input_passwd input_passwdlen)
  ```

  **C implementation:** [pwhash_argon2i.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-217)

  Source: [crypto_pwhash_argon2i.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_da1133c3298e42ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8096)

  **Call shape [`crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8096):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strbytes()
  ```

  <a id="worked-capi_df799ca12c52ef72"></a>
  **LMX example · `crypto_pwhash_argon2i_strbytes`**

  Compare the result of `crypto_pwhash_argon2i_strbytes` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured crypto\libsodium\crypto_pwhash_argon2i_strbytes()
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pwhash_argon2i.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-64)

  Source: [crypto_pwhash_argon2i.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df799ca12c52ef72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7039)

  **Call shape [`crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7039):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strprefix()
  ```

  **C implementation:** [pwhash_argon2i.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-70)

  Source: [crypto_pwhash_argon2i.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9767667f50beb2e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L6565)

  **Call shape [`crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L6565):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **C implementation:** [pwhash_argon2id.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-136)

  Source: [crypto_pwhash_argon2id.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5fee9e0711941ec0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L7117)

  **Call shape [`crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L7117):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_alg_argon2id13()
  ```

  **C implementation:** [pwhash_argon2id.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-18)

  Source: [crypto_pwhash_argon2id.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0c22c1891d171433).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8101)

  **Call shape [`crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8101):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_max()
  ```

  **C implementation:** [pwhash_argon2id.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-31)

  Source: [crypto_pwhash_argon2id.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_13bb9553631dec1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8106)

  **Call shape [`crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8106):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_min()
  ```

  **C implementation:** [pwhash_argon2id.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-24)

  Source: [crypto_pwhash_argon2id.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_16c40e0591b4c8f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8111)

  **Call shape [`crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8111):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_interactive()
  ```

  **C implementation:** [pwhash_argon2id.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-106)

  Source: [crypto_pwhash_argon2id.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8fead4cac59e58d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8116)

  **Call shape [`crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8116):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_max()
  ```

  **C implementation:** [pwhash_argon2id.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-93)

  Source: [crypto_pwhash_argon2id.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4704c7f96beb590).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8121)

  **Call shape [`crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8121):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_min()
  ```

  **C implementation:** [pwhash_argon2id.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-86)

  Source: [crypto_pwhash_argon2id.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d973cb2baad79e98).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8126)

  **Call shape [`crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8126):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_moderate()
  ```

  **C implementation:** [pwhash_argon2id.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-118)

  Source: [crypto_pwhash_argon2id.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ae8031a172111465).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8131)

  **Call shape [`crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8131):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_sensitive()
  ```

  **C implementation:** [pwhash_argon2id.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-130)

  Source: [crypto_pwhash_argon2id.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8de48d923bf20e18).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8136)

  **Call shape [`crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8136):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_interactive()
  ```

  **C implementation:** [pwhash_argon2id.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-100)

  Source: [crypto_pwhash_argon2id.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L68)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f87dd5bab364025).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8141)

  **Call shape [`crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8141):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_max()
  ```

  **C implementation:** [pwhash_argon2id.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-79)

  Source: [crypto_pwhash_argon2id.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e338a175c96c300).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8146)

  **Call shape [`crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8146):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_min()
  ```

  **C implementation:** [pwhash_argon2id.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-72)

  Source: [crypto_pwhash_argon2id.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d57359cd2e9417ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8151)

  **Call shape [`crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L8151):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_moderate()
  ```

  **C implementation:** [pwhash_argon2id.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-112)

  Source: [crypto_pwhash_argon2id.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_803061d855ed43a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8156)

  **Call shape [`crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8156):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_sensitive()
  ```

  **C implementation:** [pwhash_argon2id.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-124)

  Source: [crypto_pwhash_argon2id.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5152039162c9f07d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8161)

  **Call shape [`crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8161):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_max()
  ```

  **C implementation:** [pwhash_argon2id.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-45)

  Source: [crypto_pwhash_argon2id.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dce9e92f2fa3e92a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8166)

  **Call shape [`crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8166):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_min()
  ```

  **C implementation:** [pwhash_argon2id.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-38)

  Source: [crypto_pwhash_argon2id.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dc958171ca833fb1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8171)

  **Call shape [`crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8171):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_saltbytes()
  ```

  **C implementation:** [pwhash_argon2id.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-52)

  Source: [crypto_pwhash_argon2id.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_01e7a85deb6823f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L2935)

  **Call shape [`crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L2935):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_argon2id.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-182)

  Source: [crypto_pwhash_argon2id.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_092e8b9e2219a0a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3044)

  **Call shape [`crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3044):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_argon2i.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=en#line-290)

  Source: [crypto_pwhash_argon2id.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_823c81712694244a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3009)

  **Call shape [`crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3009):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_verify(input_str input_passwd input_passwdlen)
  ```

  **C implementation:** [pwhash_argon2id.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-213)

  Source: [crypto_pwhash_argon2id.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e429f4ff4397af81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8176)

  **Call shape [`crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8176):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strbytes()
  ```

  **C implementation:** [pwhash_argon2id.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-60)

  Source: [crypto_pwhash_argon2id.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38876971f833cb8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7044)

  **Call shape [`crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7044):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strprefix()
  ```

  **C implementation:** [pwhash_argon2id.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=en#line-66)

  Source: [crypto_pwhash_argon2id.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_230ffc520549a12a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Keys from existing key material

Deriving subkeys associates the source key with a context, identifier or additional input defined by the selected KDF.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `k`, `subkey`, `subkey_len`, `subkey_id`, `ctx` | Libsodium KDF takes a master key, numeric subkey ID and fixed context; subkey receives subkey_len bytes. Keygen fills the master key. |
| PSA: `operation`, `alg`, `capacity`, `step` | Operation holds derivation state; alg selects the algorithm and step the next input’s role. Capacity limits output bytes. |
| `data`, `data_length`, `value`, `private_key`, `peer_key`, `peer_key_length` | The selected step takes bytes, an integer or key-agreement material. A private key is an ID, while a peer key is a buffer. |
| `output`, `output_length`, `attributes`, `expected`, `expected_length` | Output receives derived bytes; output_key creates a key using attributes. Verify compares derivation with expected bytes of the supplied length. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Additional production parameters for the derived key. The custom form reads `custom` and separate `custom_data` bytes; the ext form reads `params`, with `params_data_length` giving the byte length of `params->data`. |

- [`crypto\crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7816)

  **Call shape [`crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7816):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_max()
  ```

  **C implementation:** [kdf_blake2b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=en#line-14)

  Source: [crypto_kdf_blake2b.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1619d7b83e6d8931).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7821)

  **Call shape [`crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7821):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_min()
  ```

  **C implementation:** [kdf_blake2b.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=en#line-8)

  Source: [crypto_kdf_blake2b.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3fd4687f2599436).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826)

  **Call shape [`crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_contextbytes()
  ```

  **C implementation:** [kdf_blake2b.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=en#line-20)

  Source: [crypto_kdf_blake2b.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2c071fd297575f50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L6344)

  **Call shape [`crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L6344):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
  ```

  **C implementation:** [kdf_blake2b.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=en#line-31)

  Source: [crypto_kdf_blake2b.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d7718089b83fb59d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831)

  **Call shape [`crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_keybytes()
  ```

  **C implementation:** [kdf_blake2b.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=en#line-26)

  Source: [crypto_kdf_blake2b.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c029dd1a84038832).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7836)

  **Call shape [`crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7836):**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_max()
  ```

  **C implementation:** [crypto_kdf.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-18)

  Source: [crypto_kdf.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L23)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9e7d3cc37df892f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7841)

  **Call shape [`crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7841):**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_min()
  ```

  **C implementation:** [crypto_kdf.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-12)

  Source: [crypto_kdf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b1025be23f553c8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846)

  **Call shape [`crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846):**

  ```lm2
  crypto\libsodium\crypto_kdf_contextbytes()
  ```

  **C implementation:** [crypto_kdf.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-24)

  Source: [crypto_kdf.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_85567a7eda122d4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L6326)

  **Call shape [`crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L6326):**

  ```lm2
  crypto\libsodium\crypto_kdf_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
  ```

  **C implementation:** [crypto_kdf.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-36)

  Source: [crypto_kdf.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c1263ef774ba3c78).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7891)

  **Call shape [`crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7891):**

  ```lm2
  crypto\libsodium\crypto_kdf_keybytes()
  ```

  **C implementation:** [crypto_kdf.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-30)

  Source: [crypto_kdf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b66efed617127f94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9459)

  **Call shape [`crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9459):**

  ```lm2
  crypto\libsodium\crypto_kdf_keygen(input_k)
  ```

  **C implementation:** [crypto_kdf.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-46)

  Source: [crypto_kdf.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d93ab2862c3b5409).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7019)

  **Call shape [`crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7019):**

  ```lm2
  crypto\libsodium\crypto_kdf_primitive()
  ```

  **C implementation:** [crypto_kdf.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=en#line-6)

  Source: [crypto_kdf.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bedff9519fb84c08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25333)

  Abort a key derivation operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25333):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the \c
  operation structure itself. Once aborted, the operation object can be reused
  for another operation by calling psa_key_derivation_setup() again.

  This function may be called at any time after the operation
  object has been initialized as described in #psa_key_derivation_operation_t.

  In particular, it is valid to call psa_key_derivation_abort() twice, or to
  call psa_key_derivation_abort() on an operation that has not been set up.

  </details>

  **C implementation:** [psa_crypto.c:5726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5726)

  Source: [crypto.h:4082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4082) · [crypto.h:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4105)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dbb04053485ce555).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L15899)

  Retrieve the current capacity of a key derivation operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L15899):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_get_capacity(input_operation input_capacity)
  ```

  <a id="worked-capi_bac40cc3f1cab66d"></a>
  **LMX example · `psa_key_derivation_get_capacity`**

  Call `psa_key_derivation_get_capacity` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed crypto\mbedtls\psa_key_derivation_get_capacity(operation capacity)
  int: matched observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  The capacity of a key derivation is the maximum number of bytes that it can
  return. When you get *N* bytes of output from a key derivation operation,
  this reduces its capacity by *N*.

  </details>

  **C implementation:** [psa_crypto.c:5796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5796)

  Source: [crypto.h:3317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3317) · [crypto.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bac40cc3f1cab66d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21784)

  Provide an input for key derivation or key agreement.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21784):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_bytes(input_operation input_step input_data input_data_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Which inputs are required and in what order depends on the algorithm.
  Refer to the documentation of each key derivation or key agreement
  algorithm for information.

  This function passes direct inputs, which is usually correct for
  non-secret inputs. To pass a secret input, which should be in a key
  object, call psa_key_derivation_input_key() instead of this function.
  Refer to the documentation of individual step types
  (`PSA_KEY_DERIVATION_INPUT_xxx` values of type ::psa_key_derivation_step_t)
  for more information.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  step is not compatible with the operation's algorithm, or
  step does not allow direct inputs.

  </details>

  **C implementation:** [psa_crypto.c:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-7676)

  Source: [crypto.h:3377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3377) · [crypto.h:3417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9d7d109f6208d89).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L21864)

  Provide a numeric input for key derivation or key agreement.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L21864):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_integer(input_operation input_step input_value)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Which inputs are required and in what order depends on the algorithm.
  However, when an algorithm requires a particular order, numeric inputs
  usually come first as they tend to be configuration parameters.
  Refer to the documentation of each key derivation or key agreement
  algorithm for information.

  This function is used for inputs which are fixed-size non-negative
  integers.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  step is not compatible with the operation's algorithm, or
  step does not allow numeric inputs.

  </details>

  **C implementation:** [psa_crypto.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-7697)

  Source: [crypto.h:3423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3423) · [crypto.h:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_272ab15948d727d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L21842)

  Provide an input for key derivation in the form of a key.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key allows neither #PSA_KEY_USAGE_DERIVE nor
  #PSA_KEY_USAGE_VERIFY_DERIVATION, or it doesn't allow this
  algorithm.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L21842):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_key(input_operation input_step input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Which inputs are required and in what order depends on the algorithm.
  Refer to the documentation of each key derivation or key agreement
  algorithm for information.

  This function obtains input from a key object, which is usually correct for
  secret inputs or for non-secret personalization strings kept in the key
  store. To pass a non-secret parameter which is not in the key store,
  call psa_key_derivation_input_bytes() instead of this function.
  Refer to the documentation of individual step types
  (`PSA_KEY_DERIVATION_INPUT_xxx` values of type ::psa_key_derivation_step_t)
  for more information.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  step is not compatible with the operation's algorithm, or
  step does not allow key inputs of the given type
  or does not allow key inputs at all.

  note: Once all inputs steps are completed, the operations will allow:
  - psa_key_derivation_output_bytes() if each input was either a direct input
  or  a key with #PSA_KEY_USAGE_DERIVE set;
  - psa_key_derivation_output_key() or psa_key_derivation_output_key_custom()
  if the input for step
  #PSA_KEY_DERIVATION_INPUT_SECRET or #PSA_KEY_DERIVATION_INPUT_PASSWORD
  was from a key slot with #PSA_KEY_USAGE_DERIVE and each other input was
  either a direct input or a key with #PSA_KEY_USAGE_DERIVE set;
  - psa_key_derivation_verify_bytes() if each input was either a direct input
  or  a key with #PSA_KEY_USAGE_VERIFY_DERIVATION set;
  - psa_key_derivation_verify_key() under the same conditions as
  psa_key_derivation_verify_bytes().

  </details>

  **C implementation:** [psa_crypto.c:7705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-7705)

  Source: [crypto.h:3465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3465) · [crypto.h:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_88d03291682cb896).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L21817)

  Perform a key agreement and use the shared secret as input to a key derivation.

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
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this key agreement `step`,
  or the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L21817):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_key_agreement(input_operation input_step input_private_key input_peer_key input_peer_key_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A key agreement algorithm takes two inputs: a private key `private_key`
  a public key `peer_key.`
  The result of this function is passed as input to a key derivation.
  The output of this key derivation can be extracted by reading from the
  resulting operation to produce keys and other cryptographic material.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  alg (`PSA_ALG_XXX` value such that
  #PSA_ALG_IS_KEY_AGREEMENT(`alg`) is true
  and #PSA_ALG_IS_RAW_KEY_AGREEMENT(`alg`)
  is false).
  The operation must be ready for an
  input of the type given by `step.`
  private_key is not compatible with `alg`,
  or `peer_key` is not valid for `alg` or not compatible with
  private_key, or `step` does not allow an input resulting
  from a key agreement.
  alg is not supported or is not a key derivation algorithm.

  </details>

  **C implementation:** [psa_crypto.c:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-7855)

  Source: [crypto.h:3533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3533) · [crypto.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bc63c1a5421d6f8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23258)

  Return an initial value for a key derivation operation object.

  **Call shape [`psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23258):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-219)

  Source: [crypto.h:3250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3250) · [crypto.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_df5f005509b37845).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21914)

  Read some data from a key derivation operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  One of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21914):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_bytes(input_operation input_output input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function calculates output bytes from a key derivation algorithm and
  return those bytes.
  If you view the key derivation's output as a stream of bytes, this
  function destructively reads the requested number of bytes from the
  stream.
  The operation's capacity decreases by the number of bytes read.

  If this function returns an error status other than
  #PSA_ERROR_INSUFFICIENT_DATA, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  output_length bytes. Note that in this case,
  no output is written to the output buffer.
  The operation's capacity is set to 0, thus
  subsequent calls to this function will not
  succeed, even with a smaller output buffer.

  </details>

  **C implementation:** [psa_crypto.c:6260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-6260)

  Source: [crypto.h:3603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3603) · [crypto.h:3643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3643)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74efe395d72e9c0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L15847)

  Derive a key from an ongoing key derivation operation.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L15847):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key(input_attributes input_operation input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function calculates output bytes from a key derivation algorithm
  and uses those bytes to generate a key deterministically.
  The key's location, usage policy, type and size are taken from
  attributes.

  If you view the key derivation's output as a stream of bytes, this
  function destructively reads as many bytes as required from the
  stream.
  The operation's capacity decreases by the number of bytes read.

  If this function returns an error status other than
  #PSA_ERROR_INSUFFICIENT_DATA, the operation enters an error
  state and must be aborted by calling psa_key_derivation_abort().

  How much output is produced and consumed from the operation, and how
  the key is derived, depends on the key type and on the key size
  (denoted `bits` below):

  - For key types for which the key is an arbitrary sequence of bytes
  of a given size, this function is functionally equivalent to
  calling #psa_key_derivation_output_bytes
  and passing the resulting output to #psa_import_key.
  However, this function has a security benefit:
  if the implementation provides an isolation boundary then
  the key material is not exposed outside the isolation boundary.
  As a consequence, for these key types, this function always consumes
  exactly (`bits` / 8) bytes from the operation.
  The following key types defined in this specification follow this scheme:

  - #PSA_KEY_TYPE_AES;
  - #PSA_KEY_TYPE_ARIA;
  - #PSA_KEY_TYPE_CAMELLIA;
  - #PSA_KEY_TYPE_DERIVE;
  - #PSA_KEY_TYPE_HMAC;
  - #PSA_KEY_TYPE_PASSWORD_HASH.

  - For ECC keys on a Montgomery elliptic curve
  (#PSA_KEY_TYPE_ECC_KEY_PAIR(`curve`) where `curve` designates a
  Montgomery curve), this function always draws a byte string whose
  length is determined by the curve, and sets the mandatory bits
  accordingly. That is:

  - Curve25519 (#PSA_ECC_FAMILY_MONTGOMERY, 255 bits): draw a 32-byte
  string and process it as specified in RFC 7748 §5.
  - Curve448 (#PSA_ECC_FAMILY_MONTGOMERY, 448 bits): draw a 56-byte
  string and process it as specified in RFC 7748 §5.

  - For key types for which the key is represented by a single sequence of
  bits bits with constraints as to which bit sequences are acceptable,
  this function draws a byte string of length (`bits` / 8) bytes rounded
  up to the nearest whole number of bytes. If the resulting byte string
  is acceptable, it becomes the key, otherwise the drawn bytes are discarded.
  This process is repeated until an acceptable byte string is drawn.
  The byte string drawn from the operation is interpreted as specified
  for the output produced by psa_export_key().
  The following key types defined in this specification follow this scheme:

  - #PSA_KEY_TYPE_DES.
  Force-set the parity bits, but discard forbidden weak keys.
  For 2-key and 3-key triple-DES, the three keys are generated
  successively (for example, for 3-key triple-DES,
  if the first 8 bytes specify a weak key and the next 8 bytes do not,
  discard the first 8 bytes, use the next 8 bytes as the first key,
  and continue reading output from the operation to derive the other
  two keys).
  - Finite-field Diffie-Hellman keys (#PSA_KEY_TYPE_DH_KEY_PAIR(`group`)
  where `group` designates any Diffie-Hellman group) and
  ECC keys on a Weierstrass elliptic curve
  (#PSA_KEY_TYPE_ECC_KEY_PAIR(`curve`) where `curve` designates a
  Weierstrass curve).
  For these key types, interpret the byte string as integer
  in big-endian order. Discard it if it is not in the range
  [0, *N* - 2] where *N* is the boundary of the private key domain
  (the prime *p* for Diffie-Hellman, the subprime *q* for DSA,
  or the order of the curve's base point for ECC).
  Add 1 to the resulting integer and use this as the private key *x*.
  This method allows compliance to NIST standards, specifically
  the methods titled "key-pair generation by testing candidates"
  in NIST SP 800-56A §5.6.1.1.4 for Diffie-Hellman,
  in FIPS 186-4 §B.1.2 for DSA, and
  in NIST SP 800-56A §5.6.1.2.2 or
  FIPS 186-4 §B.4.2 for elliptic curve keys.

  - For other key types, including #PSA_KEY_TYPE_RSA_KEY_PAIR,
  the way in which the operation output is consumed is
  implementation-defined.

  In all cases, the data that is read is discarded from the operation.
  The operation's capacity is decreased by the number of bytes read.

  For algorithms that take an input step #PSA_KEY_DERIVATION_INPUT_SECRET,
  the input to that step must be provided with psa_key_derivation_input_key().
  Future versions of this specification may include additional restrictions
  on the derived key based on the attributes and strength of the secret key.

  0 on failure.

  note: This function is equivalent to calling
  psa_key_derivation_output_key_custom()
  with the custom production parameters #PSA_CUSTOM_KEY_PARAMETERS_INIT
  and `custom_data_length == 0` (i.e. `custom_data` is empty).

  </details>

  **C implementation:** [psa_crypto.c:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-6748)

  Source: [crypto.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3648) · [crypto.h:3798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3798)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_550ea21bd2f54098).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L15774)

  Derive a key from an ongoing key derivation operation with custom production parameters.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L15774):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_custom(input_attributes input_operation input_custom input_custom_data input_custom_data_length input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See the description of psa_key_derivation_out_key() for the operation of
  this function with the default production parameters.
  Mbed TLS currently does not currently support any non-default production
  parameters.

  0 on failure.

  note: This function is experimental and may change in future minor
  versions of Mbed TLS.

  </details>

  **C implementation:** [psa_crypto.c:6678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-6678)

  Source: [crypto.h:3803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3803) · [crypto.h:3870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3870)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4218d945646c7309).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15814)

  Derive a key from an ongoing key derivation operation with custom production parameters.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15814):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_ext(input_attributes input_operation input_params input_params_data_length input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  0 on failure.

  note:
  This is a deprecated variant of psa_key_derivation_output_key_custom().
  It is equivalent except that the associated variable-length data
  is passed in `params->data` instead of a separate parameter.
  This function will be removed in a future version of Mbed TLS.

  </details>

  **C implementation:** [psa_crypto.c:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-6734)

  Source: [crypto.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3884) · [crypto.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3952)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b75b215a962195f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L21933)

  Set the maximum capacity of a key derivation operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L21933):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_set_capacity(input_operation input_capacity)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The capacity of a key derivation operation is the maximum number of bytes
  that the key derivation operation can return from this point onwards.

  capacity is larger than the operation's current capacity.
  In this case, the operation object remains valid and its capacity
  remains unchanged.

  </details>

  **C implementation:** [psa_crypto.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5808)

  Source: [crypto.h:3340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3340) · [crypto.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_218d14f95f1fd715).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21760)

  Set up a key derivation operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21760):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_setup(input_operation input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A key derivation algorithm takes some inputs and uses them to generate
  a byte stream in a deterministic way.
  This byte stream can be used to produce keys and other
  cryptographic material.

  To derive a key:
  -# Start with an initialized object of type #psa_key_derivation_operation_t.
  -# Call psa_key_derivation_setup() to select the algorithm.
  -# Provide the inputs for the key derivation by calling
  psa_key_derivation_input_bytes() or psa_key_derivation_input_key()
  as appropriate. Which inputs are needed, in what order, and whether
  they may be keys and if so of what type depends on the algorithm.
  -# Optionally set the operation's maximum capacity with
  psa_key_derivation_set_capacity(). You may do this before, in the middle
  of or after providing inputs.

  For some algorithms, this step is mandatory
  because the output depends on the maximum capacity.
  -# To derive a key, call psa_key_derivation_output_key() or
  psa_key_derivation_output_key_custom(). To derive a byte string for a different purpose, call
  psa_key_derivation_output_bytes(). Successive calls to these functions use successive output bytes
  calculated by the key derivation algorithm.
  -# Clean up the key derivation operation object with
  psa_key_derivation_abort().

  If this function returns an error, the key derivation operation object is
  not changed.

  If an error occurs at any step after a call to psa_key_derivation_setup(),
  the operation will need to be reset by a call to psa_key_derivation_abort().

  Implementations must reject an attempt to derive a key of size 0.

  alg is not a key derivation algorithm.
  alg is not supported or is not a key derivation algorithm.

  </details>

  **C implementation:** [psa_crypto.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-6950)

  Source: [crypto.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3254) · [crypto.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91404c1c50875221).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21739)

  Compare output data from a key derivation operation to an expected value.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The output was read successfully, but it differs from the expected
  output.
  #PSA_ERROR_NOT_PERMITTED
  One of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream example:**

  ```c
  psa_key_derivation_output_bytes(operation, tmp, output_length);
  if (memcmp(output, tmp, output_length) != 0)
      return PSA_ERROR_INVALID_SIGNATURE;
  ```

  **Call shape [`psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L21739):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_verify_bytes(input_operation input_expected input_expected_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function calculates output bytes from a key derivation algorithm and
  compares those bytes to an expected value in constant time.
  If you view the key derivation's output as a stream of bytes, this
  function destructively reads the expected number of bytes from the
  stream before comparing them.
  The operation's capacity decreases by the number of bytes read.

  This is functionally equivalent to the following code:
  except (1) it works even if the key's policy does not allow outputting the
  bytes, and (2) the comparison will be done in constant time.

  If this function returns an error status other than
  #PSA_ERROR_INSUFFICIENT_DATA or #PSA_ERROR_INVALID_SIGNATURE,
  the operation enters an error state and must be aborted by calling
  psa_key_derivation_abort().

  output_length bytes. Note that in this case,
  the operation's capacity is set to 0, thus
  subsequent calls to this function will not
  succeed, even with a smaller expected output.

  </details>

  Source: [crypto.h:3960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3960) · [crypto.h:4013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4013)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dc65b22fecd9d95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L21892)

  Compare output data from a key derivation operation to an expected value stored in a key object.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The output was read successfully, but if differs from the expected
  output.
  #PSA_ERROR_INVALID_HANDLE
  The key passed as the expected value does not exist.
  #PSA_ERROR_INVALID_ARGUMENT
  The key passed as the expected value has an invalid type.
  #PSA_ERROR_NOT_PERMITTED
  The key passed as the expected value does not allow this usage or
  this algorithm; or one of the inputs was a key whose policy didn't
  allow #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  the length of the expected value. In this case,
  the operation's capacity is set to 0, thus
  subsequent calls to this function will not
  succeed, even with a smaller expected output.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L21892):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_verify_key(input_operation input_expected)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function calculates output bytes from a key derivation algorithm and
  compares those bytes to an expected value, provided as key of type
  #PSA_KEY_TYPE_PASSWORD_HASH.
  If you view the key derivation's output as a stream of bytes, this
  function destructively reads the number of bytes corresponding to the
  length of the expected value from the stream before comparing them.
  The operation's capacity decreases by the number of bytes read.

  This is functionally equivalent to exporting the key and calling
  psa_key_derivation_verify_bytes() on the result, except that it
  works even if the key cannot be exported.

  If this function returns an error status other than
  #PSA_ERROR_INSUFFICIENT_DATA or #PSA_ERROR_INVALID_SIGNATURE,
  the operation enters an error state and must be aborted by calling
  psa_key_derivation_abort().

  </details>

  Source: [crypto.h:4018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4018) · [crypto.h:4078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4078)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6116d8d902870251).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### HKDF: extract and expand

Extract obtains an intermediate key; expand produces the requested output length with the supplied info.

| Arguments | Purpose and use |
| --- | --- |
| `ikm`, `ikm_len`, `ikm_size`, `salt`, `salt_len`, `salt_size` | Extract takes input key material and a salt; sizes are bytes. |
| `prk`, `prk_len`, `prk_size` | PRK is extract output and expand input; its size must suit the selected hash. |
| `info`, `info_len`, `info_size`, `ctx`, `ctx_len` | Context/info separates derived-key purposes; it is a byte string with an explicit length. |
| `okm`, `okm_len`, `okm_size`, `out`, `out_len` | Output key material and requested length. Mbed TLS HKDF output does not exceed 255 × the hash size. |
| `md`, `state` | Md selects the Mbed TLS hash; state holds incremental extract state. |

- [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7851)

  **Call shape [`crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7851):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_max()
  ```

  **C implementation:** [kdf_hkdf_sha256.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-115)

  Source: [crypto_kdf_hkdf_sha256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38d75f164add473a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7856)

  **Call shape [`crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7856):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_min()
  ```

  **C implementation:** [kdf_hkdf_sha256.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-109)

  Source: [crypto_kdf_hkdf_sha256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8397e7828a74e6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L6193)

  **Call shape [`crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L6193):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-55)

  Source: [crypto_kdf_hkdf_sha256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56e834be3ed0327a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6679)

  **Call shape [`crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6679):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-35)

  Source: [crypto_kdf_hkdf_sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5b94c12038119255).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3671)

  **Call shape [`crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3671):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_final(input_state input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-25)

  Source: [crypto_kdf_hkdf_sha256.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f65557ae95be84a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3659)

  **Call shape [`crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3659):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_init(input_state input_salt input_salt_len)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-11)

  Source: [crypto_kdf_hkdf_sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b0a63c22483cabc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3646)

  **Call shape [`crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3646):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_update(input_state input_ikm input_ikm_len)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-18)

  Source: [crypto_kdf_hkdf_sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eafab61bc37c5fac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7861)

  **Call shape [`crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7861):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
  ```

  <a id="worked-capi_9a9c67a15c857a86"></a>
  **LMX example · `crypto_kdf_hkdf_sha256_keybytes`**

  How much space does a hexadecimal display of `crypto_kdf_hkdf_sha256_keybytes()` bytes take?

  ```lm2
  size_t: bytes crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
  size_t: hexDigits bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [kdf_hkdf_sha256.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-103)

  Source: [crypto_kdf_hkdf_sha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a9c67a15c857a86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9478)

  **Call shape [`crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9478):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keygen(input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-49)

  Source: [crypto_kdf_hkdf_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_431bfc436726991f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7866)

  **Call shape [`crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7866):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_statebytes()
  ```

  **C implementation:** [kdf_hkdf_sha256.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=en#line-120)

  Source: [crypto_kdf_hkdf_sha256.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1ff2d5696381dc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7871)

  **Call shape [`crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7871):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_max()
  ```

  **C implementation:** [kdf_hkdf_sha512.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-115)

  Source: [crypto_kdf_hkdf_sha512.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_060e4e9b4ef52ee0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7876)

  **Call shape [`crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7876):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_min()
  ```

  **C implementation:** [kdf_hkdf_sha512.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-109)

  Source: [crypto_kdf_hkdf_sha512.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5f1675d3b5b6b682).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L6211)

  **Call shape [`crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L6211):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-55)

  Source: [crypto_kdf_hkdf_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_81291d6bfcce8a79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6697)

  **Call shape [`crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6697):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-35)

  Source: [crypto_kdf_hkdf_sha512.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f291b5b86eade9f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3710)

  **Call shape [`crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3710):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_final(input_state input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-25)

  Source: [crypto_kdf_hkdf_sha512.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a1a650d1b46a55c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3698)

  **Call shape [`crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3698):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_init(input_state input_salt input_salt_len)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-11)

  Source: [crypto_kdf_hkdf_sha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_47fa46365d384b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3685)

  **Call shape [`crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3685):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_update(input_state input_ikm input_ikm_len)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-18)

  Source: [crypto_kdf_hkdf_sha512.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c17e54670902303).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7881)

  **Call shape [`crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7881):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keybytes()
  ```

  **C implementation:** [kdf_hkdf_sha512.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-103)

  Source: [crypto_kdf_hkdf_sha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e177a372776592ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9497)

  **Call shape [`crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9497):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keygen(input_prk)
  ```

  **C implementation:** [kdf_hkdf_sha512.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-49)

  Source: [crypto_kdf_hkdf_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d44998fee53d5486).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7886)

  **Call shape [`crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7886):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_statebytes()
  ```

  **C implementation:** [kdf_hkdf_sha512.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=en#line-120)

  Source: [crypto_kdf_hkdf_sha512.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_06e37249b61f094d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L27571)

  **Call shape [`crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L27571):**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
  ```

  **C implementation:** [monocypher-ed25519.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-399)

  Source: [monocypher-ed25519.h:109](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_878bb623edff5862).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: monocypher: crypto_sha512_hkdf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

- [`crypto\crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27608)

  **Call shape [`crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L27608):**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
  ```

  **C implementation:** [monocypher-ed25519.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-366)

  Source: [monocypher-ed25519.h:106](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_69de428f899daf0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: monocypher: crypto_sha512_hkdf_expand](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

- [`crypto\mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L15007)

  This is the HMAC-based Extract-and-Expand Key Derivation Function (HKDF).

  **Result:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Call shape [`mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L15007):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf(input_md input_salt input_salt_len input_ikm input_ikm_len input_info input_info_len input_okm input_okm_len)
  ```

  **C implementation:** [hkdf.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=en#line-16)

  Source: [hkdf.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L32) · [hkdf.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9a4c3be5bc28245e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L15082)

  Expand the supplied `prk` into several additional pseudorandom keys, which is the output of the HKDF.

  **Result:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Call shape [`mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L15082):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_expand(input_md input_prk input_prk_len input_info input_info_len input_okm input_okm_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_hkdf instead.

  warning: This function should only be used if the security of it has been
  studied and established in that particular context (eg. TLS 1.3
  key schedule). For standard HKDF security guarantees use

  </details>

  **C implementation:** [hkdf.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=en#line-63)

  Source: [hkdf.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L90) · [hkdf.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77ca5e4580fcf940).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L15053)

  Take the input keying material `ikm` and extract from it a fixed-length pseudorandom key `prk.`

  **Result:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Call shape [`mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L15053):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_extract(input_md input_salt input_salt_len input_ikm input_ikm_len input_prk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_hkdf instead.

  warning: This function should only be used if the security of it has been
  studied and established in that particular context (eg. TLS 1.3
  key schedule). For standard HKDF security guarantees use

  </details>

  **C implementation:** [hkdf.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=en#line-36)

  Source: [hkdf.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L61) · [hkdf.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_99026d1403eeb74c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HKDF](https://en.wikipedia.org/wiki/HKDF) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Wikipedia: Key derivation function](https://en.wikipedia.org/wiki/Key_derivation_function) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### scrypt

Memory and computation parameters determine the cost of deriving a key from a password.

| Arguments | Purpose and use |
| --- | --- |
| `passwd`, `passwdlen`, `salt`, `saltlen` | Password and salt are byte buffers with separate explicit lengths. |
| `N`, `r`, `p`, `opslimit`, `memlimit` | Low-level scrypt takes cost N, block size r and parallelization p; the high-level API takes opslimit and a byte memlimit. |
| `out`, `outlen`, `buf`, `buflen`, `str` | Out/buf receives derived bytes; str holds an encoded password hash for verify/needs_rehash. |

- [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L6515)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L6515):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-158)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_09add31a8de09e8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8256)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8256):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_max()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-74)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7139a1267eef2e0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8261)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L8261):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_min()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-68)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f350bb8da6bfa8c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L3215)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L3215):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_ll(input_passwd input_passwdlen input_salt input_saltlen input_N input_r input_p input_buf input_buflen)
  ```

  **C implementation:** [crypto_scrypt-common.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fcrypto_scrypt-common.c&lang=en#line-244)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63fb6d1ef35a9559).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8266)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8266):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-140)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac61a7386161c6df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8271)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8271):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_max()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-128)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c99ca2a6d79b330d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8276)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8276):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_min()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-122)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a4343603bd190822).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8281)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8281):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-152)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_860812f33189d01b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8286)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L8286):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-134)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4c554f10bc4b504).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8291)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L8291):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_max()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-116)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63275bc51d8461e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8296)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L8296):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_min()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-110)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7aaf81cc09a39f20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8301)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L8301):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-146)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_84fa5403bda99924).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8306)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L8306):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_max()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-86)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4faf2549121cccfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8311)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L8311):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_min()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-80)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3c090d0eafce45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8316)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8316):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_saltbytes()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-92)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8cdd2e63dbd01d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L2953)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L2953):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-191)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_59713471c680310c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3051)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L3051):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-275)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf0c4b208d0812ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3016)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3016):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_verify(input_str input_passwd input_passwdlen)
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-245)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5563b58084b3cc2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
  ```

  <a id="worked-capi_d24a59b115457b86"></a>
  **LMX example · `crypto_pwhash_scryptsalsa208sha256_strbytes`**

  Compare the result of `crypto_pwhash_scryptsalsa208sha256_strbytes` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
  int: atLeast16 measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [pwhash_scryptsalsa208sha256.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-98)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d24a59b115457b86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7054)

  **Call shape [`crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L7054):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strprefix()
  ```

  **C implementation:** [pwhash_scryptsalsa208sha256.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=en#line-104)

  Source: [crypto_pwhash_scryptsalsa208sha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_877eed32ca1de9ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Password-authenticated key exchange

PAKE state connects the password, peer roles and the sequence of input and output messages.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `inputs`, `cipher_suite`, `role` | A J-PAKE/PSA context holds exchange progress; the cipher suite and role select parameters and participant side. |
| `secret`, `password_len`, `user_id`, `user_id_len`, `user_id_size`, `peer_id`, `peer_id_len`, `peer_id_size` | The password and participant identities are buffers with byte lengths. |
| `buf`, `len`, `olen`, `buffer`, `buffer_size`, `buffer_length`, `step` | Read/input consumes an exchange step; write/output writes it to a buffer and reports its length. Step selects the PSA PAKE component type. |
| `hash`, `curve`, `point_format`, `algorithm`, `primitive`, `f_rng`, `p_rng` | Both parties use matching hash/curve and point format; an RNG is passed with its state. |
| `password`, `peer_id_length`, `peer_len`, `user_len`, `input_length`, `output_size`, `output_length` | `set_password_key` uses `password` as a password-key ID. `peer_len`/`user_len` and `peer_id_length` receive identity lengths. `input_length` is step input size, `output_size` its output-buffer capacity, and `output_length` the bytes written. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L23965)

  Check if an ECJPAKE context is ready for use.

  **Result:** `0` if the context is ready for use.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA otherwise.

  **Call shape [`mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L23965):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_check(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check if context is ready for use

  </details>

  **C implementation:** [ecjpake.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-142)

  Source: [ecjpake.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L139) · [ecjpake.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cce65f7b5042fa27).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L18130)

  Derive the shared secret (TLS: Pre-Master Secret).

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L18130):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_derive_secret(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **C implementation:** [ecjpake.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-759)

  Source: [ecjpake.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L226) · [ecjpake.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad51ba928285282e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L24743)

  This clears an ECJPAKE context and frees any embedded data structure.

  **Call shape [`mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L24743):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must point to an initialized ECJPAKE context.

  Free context

  </details>

  **C implementation:** [ecjpake.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-70)

  Source: [ecjpake.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L67) · [ecjpake.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1315a0a4fe99f3b5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L24749)

  Initialize an ECJPAKE context.

  **Call shape [`mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L24749):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ecjpake.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-50)

  Source: [ecjpake.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L47) · [ecjpake.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_40be432d910d6286).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L18053)

  Read and process the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L18053):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_one(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read and process the first round message

  </details>

  **C implementation:** [ecjpake.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-516)

  Source: [ecjpake.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L513) · [ecjpake.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_60f7bcf8a97a18cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L18064)

  Read and process the second round message (TLS: contents of the Client/ServerKeyExchange).

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L18064):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_two(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read and process second round message (C: 7.4.2.5, S: 7.4.2.6)

  </details>

  **C implementation:** [ecjpake.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-566)

  Source: [ecjpake.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L563) · [ecjpake.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d5c1fe616842e7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11569)

  Checkup routine

  **Result:** 0 if successful, or 1 if a test failed

  **Call shape [`mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11569):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_self_test(input_verbose)
  ```

  **C implementation — source variants:** [ecjpake.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-831) · [ecjpake.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-1053)

  Source: [ecjpake.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L1050) · [ecjpake.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2402bc260724de9b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L18079)

  Set the point format for future reads and writes.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if `point_format`
  is invalid.

  **Call shape [`mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L18079):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_set_point_format(input_ctx input_point_format)
  ```

  **C implementation:** [ecjpake.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-126)

  Source: [ecjpake.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L118) · [ecjpake.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d94633d6a1e7ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18104)

  Set up an ECJPAKE context for use.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18104):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_setup(input_ctx input_role input_hash input_curve input_secret input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Setup context

  note: Currently the only values for hash/curve allowed by the
  standard are #MBEDTLS_MD_SHA256/#MBEDTLS_ECP_DP_SECP256R1.

  </details>

  **C implementation:** [ecjpake.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-93)

  Source: [ecjpake.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L90) · [ecjpake.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_321a9859a2ea9f37).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L18146)

  Generate and write the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L18146):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_one(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **C implementation:** [ecjpake.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-529)

  Source: [ecjpake.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L144) · [ecjpake.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56be17fd6a70e102).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L18162)

  Generate and write the second round message (TLS: contents of the Client/ServerKeyExchange).

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L18162):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_two(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **C implementation:** [ecjpake.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-652)

  Source: [ecjpake.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L186) · [ecjpake.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e2122ea8d9dcd5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L18178)

  Write the shared key material to be passed to a Key Derivation Function as described in RFC8236.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L18178):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_shared_key(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **C implementation:** [ecjpake.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=en#line-793)

  Source: [ecjpake.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L249) · [ecjpake.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cdbea3bce1c7cafb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L15498)

  Get the cipher suite from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Cipher_suite hasn't been set yet.

  **Call shape [`psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L15498):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_cipher_suite(input_inputs input_cipher_suite)
  ```

  **C implementation:** [psa_crypto.c:8747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8747)

  Source: [crypto_extra.h:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1597) · [crypto_extra.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_250e4a16cb3a61cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L15556)

  Get the password from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Password hasn't been set yet.

  **Call shape [`psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L15556):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password(input_inputs input_buffer input_buffer_size input_buffer_length)
  ```

  **C implementation:** [psa_crypto.c:8667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8667)

  Source: [crypto_extra.h:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1517) · [crypto_extra.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1529)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6c5bccd53e95bf1e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L15512)

  Get the length of the password in bytes from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Password hasn't been set yet.

  **Call shape [`psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L15512):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password_len(input_inputs input_password_len)
  ```

  **C implementation:** [psa_crypto.c:8654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8654)

  Source: [crypto_extra.h:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1503) · [crypto_extra.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1513)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b02202dc32d0e513).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L15574)

  Get the peer id from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Peer id hasn't been set yet.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `peer_id` is too small.

  **Call shape [`psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L15574):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer(input_inputs input_peer_id input_peer_id_size input_peer_id_length)
  ```

  **C implementation:** [psa_crypto.c:8729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8729)

  Source: [crypto_extra.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1579) · [crypto_extra.h:1593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1593)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2ce6bf81a75b545a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L15525)

  Get the length of the peer id in bytes from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Peer id hasn't been set yet.

  **Call shape [`psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L15525):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer_len(input_inputs input_peer_len)
  ```

  <a id="worked-capi_5a1d0cfd383b2367"></a>
  **LMX example · `psa_crypto_driver_pake_get_peer_len`**

  Call `psa_crypto_driver_pake_get_peer_len` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed crypto\mbedtls\psa_crypto_driver_pake_get_peer_len(inputs peer_len)
  int: matched observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [psa_crypto.c:8716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8716)

  Source: [crypto_extra.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1547) · [crypto_extra.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a1d0cfd383b2367).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L15592)

  Get the user id from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  User id hasn't been set yet.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `user_id` is too small.

  **Call shape [`psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L15592):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user(input_inputs input_user_id input_user_id_size input_user_id_len)
  ```

  **C implementation:** [psa_crypto.c:8698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8698)

  Source: [crypto_extra.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1561) · [crypto_extra.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8a6c1e5f38f601b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L15538)

  Get the length of the user id in bytes from given inputs.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  User id hasn't been set yet.

  **Call shape [`psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L15538):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user_len(input_inputs input_user_len)
  ```

  **C implementation:** [psa_crypto.c:8685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8685)

  Source: [crypto_extra.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1533) · [crypto_extra.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1543)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_913a88eb8a229daf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25371)

  Abort a PAKE operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25371):**

  ```lm2
  crypto\mbedtls\psa_pake_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the \c
  operation structure itself. Once aborted, the operation object can be reused
  for another operation by calling psa_pake_setup() again.

  This function may be called at any time after the operation
  object has been initialized as described in #psa_pake_operation_t.

  In particular, calling psa_pake_abort() after the operation has been
  terminated by a call to psa_pake_abort() or psa_pake_get_implicit_key()
  is safe and has no effect.

  </details>

  **C implementation:** [psa_crypto.c:9327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-9327)

  Source: [crypto_extra.h:2040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2040) · [crypto_extra.h:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2064)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5e4129c2824ff0fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L23276)

  Return an initial value for a PAKE cipher suite object.

  **Call shape [`psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L23276):**

  ```lm2
  crypto\mbedtls\psa_pake_cipher_suite_init()
  ```

  **Implementation in header:** [crypto_extra.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2129)

  Source: [crypto_extra.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1360) · [crypto_extra.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1362)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_970423fe5d685bb7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24338)

  Retrieve the PAKE algorithm from a PAKE cipher suite.

  **Result:** The PAKE algorithm stored in the cipher suite structure.

  **Call shape [`psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24338):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_algorithm(input_cipher_suite)
  ```

  **Implementation in header:** [crypto_extra.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2068)

  Source: [crypto_extra.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1364) · [crypto_extra.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e5e8537444b41d8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L24379)

  Retrieve the PAKE primitive bit-size from a PAKE cipher suite.

  **Result:** The PAKE primitive bit-size stored in the cipher suite structure.

  **Call shape [`psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L24379):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_bits(input_cipher_suite)
  ```

  **Implementation in header:** [crypto_extra.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2107)

  Source: [crypto_extra.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1424) · [crypto_extra.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46dffea4aaef01ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L24357)

  Retrieve the PAKE family from a PAKE cipher suite.

  **Result:** The PAKE family stored in the cipher suite structure.

  **Call shape [`psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L24357):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_family(input_cipher_suite)
  ```

  **Implementation in header:** [crypto_extra.h:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2101)

  Source: [crypto_extra.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1415) · [crypto_extra.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5364548c3e6cf9b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L24346)

  Retrieve the hash algorithm from a PAKE cipher suite.

  **Result:** The hash algorithm stored in the cipher suite structure. The return
  value is 0 if the PAKE is not parametrised by a hash algorithm or if
  the hash algorithm is not set.

  **Call shape [`psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L24346):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_hash(input_cipher_suite)
  ```

  **Implementation in header:** [crypto_extra.h:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2113)

  Source: [crypto_extra.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1433) · [crypto_extra.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1441)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a81fdd8ed59c55ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L24368)

  Retrieve the primitive from a PAKE cipher suite.

  **Result:** The primitive stored in the cipher suite structure.

  **Call shape [`psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L24368):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_primitive(input_cipher_suite)
  ```

  **Implementation in header:** [crypto_extra.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2085)

  Source: [crypto_extra.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1390) · [crypto_extra.h:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1396)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_79f6013f45111d2a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L22056)

  Declare the PAKE algorithm for the cipher suite.

  **Call shape [`psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L22056):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_algorithm(input_cipher_suite input_algorithm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overwrites any PAKE algorithm
  previously set in `cipher_suite.`

  cipher_suite becomes unspecified.

  note: For #PSA_ALG_JPAKE, the only supported hash algorithm is SHA-256.

  </details>

  **Implementation in header:** [crypto_extra.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2074)

  Source: [crypto_extra.h:1373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1373) · [crypto_extra.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e1f00fb039c7264).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22068)

  Declare the hash algorithm for a PAKE cipher suite.

  **Call shape [`psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22068):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_hash(input_cipher_suite input_hash)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overwrites any hash algorithm
  previously set in `cipher_suite.`

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  cipher_suite becomes unspecified.

  </details>

  **Implementation in header:** [crypto_extra.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2119)

  Source: [crypto_extra.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1444) · [crypto_extra.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_53064cbcb9371cc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L22081)

  Declare the primitive for a PAKE cipher suite.

  **Call shape [`psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L22081):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_primitive(input_cipher_suite input_primitive)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overwrites any primitive previously set in `cipher_suite.`

  note: For #PSA_ALG_JPAKE, the only supported primitive is ECC on the curve
  secp256r1, i.e. `PSA_PAKE_PRIMITIVE(PSA_PAKE_PRIMITIVE_TYPE_ECC,
  PSA_ECC_FAMILY_SECP_R1, 256)`.

  </details>

  **Implementation in header:** [crypto_extra.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2092)

  Source: [crypto_extra.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1399) · [crypto_extra.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1412)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0a2fe01464bafbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L22278)

  Get implicitly confirmed shared secret from a PAKE.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_KEY_DERIVATION_INPUT_SECRET is not compatible with the
  algorithm in the `output` key derivation operation.
  #PSA_ERROR_NOT_SUPPORTED
  Input from a PAKE is not supported by the algorithm in the `output`
  key derivation operation.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The PAKE operation state is not valid (it must be active, but beyond
  that validity is specific to the algorithm), or
  the library has not been previously initialized by psa_crypto_init(),
  or the state of `output` is not valid for
  the #PSA_KEY_DERIVATION_INPUT_SECRET step. This can happen if the
  step is out of order or the application has done this step already
  and it may not be repeated.
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L22278):**

  ```lm2
  crypto\mbedtls\psa_pake_get_implicit_key(input_operation input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  At this point there is a cryptographic guarantee that only the authenticated
  party who used the same password is able to compute the key. But there is no
  guarantee that the peer is the party it claims to be and was able to do so.

  That is, the authentication is only implicit. Since the peer is not
  authenticated yet, no action should be taken yet that assumes that the peer
  is who it claims to be. For example, do not access restricted files on the
  peer's behalf until an explicit authentication has succeeded.

  This function can be called after the key exchange phase of the operation
  has completed. It imports the shared secret output of the PAKE into the
  provided derivation operation. The input step
  #PSA_KEY_DERIVATION_INPUT_SECRET is used when placing the shared key
  material in the key derivation operation.

  The exact sequence of calls to perform a password-authenticated key
  exchange depends on the algorithm in use.  Refer to the documentation of
  individual PAKE algorithm types (`PSA_ALG_XXX` values of type
  ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true) for more
  information.

  When this function returns successfully, `operation` becomes inactive.
  If this function returns an error status, both `operation`
  and `key_derivation` operations enter an error state and must be aborted by
  calling psa_pake_abort() and psa_key_derivation_abort() respectively.

  </details>

  **C implementation:** [psa_crypto.c:9278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-9278)

  Source: [crypto_extra.h:1979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1979) · [crypto_extra.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_159d563db859670a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L22202)

  Provide input for a step of a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_SIGNATURE
  The verification fails for a #PSA_PAKE_STEP_ZK_PROOF input step.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and fully set
  up, and this call must conform to the algorithm's requirements
  for ordering of input and output steps), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L22202):**

  ```lm2
  crypto\mbedtls\psa_pake_input(input_operation input_step input_input input_input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Depending on the algorithm being executed, you might need to call this
  function several times or you might not need to call this at all.

  The exact sequence of calls to perform a password-authenticated key
  exchange depends on the algorithm in use.  Refer to the documentation of
  individual PAKE algorithm types (`PSA_ALG_XXX` values of type
  ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true) for more
  information.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_pake_abort().

  PSA_PAKE_STEP_XXX constants for more
  information.
  input_length is not compatible with the `operation`’s algorithm,
  or the `input` is not valid for the `operation`'s algorithm,
  cipher suite or `step.`
  step p is not supported with the `operation`'s algorithm, or the
  input is not supported for the `operation`'s algorithm, cipher
  suite or `step.`

  </details>

  **C implementation:** [psa_crypto.c:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-9201)

  Source: [crypto_extra.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1925) · [crypto_extra.h:1974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1974)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55489862d4d2ab4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23285)

  Return an initial value for a PAKE operation object.

  **Call shape [`psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23285):**

  ```lm2
  crypto\mbedtls\psa_pake_operation_init()
  ```

  **Implementation in header:** [crypto_extra.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-2135)

  Source: [crypto_extra.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1499) · [crypto_extra.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e09e97178e52f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L22231)

  Get output for a step of a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and fully set
  up, and this call must conform to the algorithm's requirements
  for ordering of input and output steps), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L22231):**

  ```lm2
  crypto\mbedtls\psa_pake_output(input_operation input_step input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Depending on the algorithm being executed, you might need to call this
  function several times or you might not need to call this at all.

  The exact sequence of calls to perform a password-authenticated key
  exchange depends on the algorithm in use.  Refer to the documentation of
  individual PAKE algorithm types (`PSA_ALG_XXX` values of type
  ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true) for more
  information.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_pake_abort().

  PSA_PAKE_STEP_XXX constants for more
  information.
  primitive are the PAKE algorithm and primitive
  in the operation's cipher suite, and `step` is
  the output step.

  step is not compatible with the operation's algorithm.
  step is not supported with the operation's algorithm.

  </details>

  **C implementation:** [psa_crypto.c:9124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-9124)

  Source: [crypto_extra.h:1864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1864) · [crypto_extra.h:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02507c020488d140).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L22154)

  Set the password for a password-authenticated key exchange from key ID.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_DERIVE flag, or it does not
  permit the `operation`'s algorithm.
  #PSA_ERROR_INVALID_ARGUMENT
  The key type for `password` is not #PSA_KEY_TYPE_PASSWORD or
  #PSA_KEY_TYPE_PASSWORD_HASH, or `password` is not compatible with
  the `operation`'s cipher suite.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size of `password` is not supported with the
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must have been set up.), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L22154):**

  ```lm2
  crypto\mbedtls\psa_pake_set_password_key(input_operation input_password)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function when the password, or a value derived from the password,
  is already present in the key store.

  password is not a valid key identifier.
  operation's cipher suite.

  </details>

  **C implementation:** [psa_crypto.c:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8810)

  Source: [crypto_extra.h:1684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1684) · [crypto_extra.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b3f07897239a1ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L22105)

  Set the peer ID for a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  The algorithm doesn't associate a second identity with the session.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  Calling psa_pake_set_peer() is invalid with the `operation`'s
  algorithm, the operation state is not valid, or the library has not
  been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L22105):**

  ```lm2
  crypto\mbedtls\psa_pake_set_peer(input_operation input_peer_id input_peer_id_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function in addition to psa_pake_set_user() for PAKE algorithms
  that associate a user identifier with each side of the session. For PAKE
  algorithms that associate a single user identifier with the session, call
  psa_pake_set_user() only.

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  peer_id is not valid for the `operation`'s algorithm and cipher
  suite.

  note: When using the built-in implementation of #PSA_ALG_JPAKE, the peer ID
  must be `"client"` (6-byte string) or `"server"` (6-byte string).
  Third-party drivers may or may not have this limitation.

  </details>

  **C implementation:** [psa_crypto.c:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8901)

  Source: [crypto_extra.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1777) · [crypto_extra.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12daeb2ce6ccc148).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L22176)

  Set the application role for a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The `role` is not a valid PAKE role in the `operation`’s algorithm.
  #PSA_ERROR_NOT_SUPPORTED
  The `role` for this algorithm is not supported or is not valid.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L22176):**

  ```lm2
  crypto\mbedtls\psa_pake_set_role(input_operation input_role)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Not all PAKE algorithms need to differentiate the communicating entities.
  It is optional to call this function for PAKEs that don't require a role
  to be specified. For such PAKEs the application role parameter is ignored,
  or #PSA_PAKE_ROLE_NONE can be passed as `role.`

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  </details>

  **C implementation:** [psa_crypto.c:8945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8945)

  Source: [crypto_extra.h:1823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1823) · [crypto_extra.h:1861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1861)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2e0d0a12fa5c4b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L22127)

  Set the user ID for a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  The value of `user_id` is not supported by the implementation.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L22127):**

  ```lm2
  crypto\mbedtls\psa_pake_set_user(input_operation input_user_id input_user_id_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function to set the user ID. For PAKE algorithms that associate a
  user identifier with each side of the session you need to call
  psa_pake_set_peer() as well. For PAKE algorithms that associate a single
  user identifier with the session, call psa_pake_set_user() only.

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  user_id is not valid for the `operation`'s algorithm and cipher
  suite.

  note: When using the built-in implementation of #PSA_ALG_JPAKE, the user ID
  must be `"client"` (6-byte string) or `"server"` (6-byte string).
  Third-party drivers may or may not have this limitation.

  </details>

  **C implementation:** [psa_crypto.c:8857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8857)

  Source: [crypto_extra.h:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1732) · [crypto_extra.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1773)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07474e6eaa736fb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22254)

  Set the session information for a password-authenticated key exchange.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The algorithm in `cipher_suite` is not a PAKE algorithm, or the
  PAKE primitive in `cipher_suite` is not compatible with the
  PAKE algorithm, or the hash algorithm in `cipher_suite` is invalid
  or not compatible with the PAKE algorithm and primitive.
  #PSA_ERROR_NOT_SUPPORTED
  The algorithm in `cipher_suite` is not a supported PAKE algorithm,
  or the PAKE primitive in `cipher_suite` is not supported or not
  compatible with the PAKE algorithm, or the hash algorithm in
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L22254):**

  ```lm2
  crypto\mbedtls\psa_pake_setup(input_operation input_cipher_suite)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to set up a password-authenticated key exchange
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_pake_operation_t, e.g.
  #PSA_PAKE_OPERATION_INIT.
  -# Call psa_pake_setup() to specify the cipher suite.
  -# Call `psa_pake_set_xxx`() functions on the operation to complete the
  setup. The exact sequence of `psa_pake_set_xxx`() functions that needs
  to be called depends on the algorithm in use.

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  A typical sequence of calls to perform a password-authenticated key
  exchange:
  -# Call psa_pake_output(operation, #PSA_PAKE_STEP_KEY_SHARE, ...) to get the
  key share that needs to be sent to the peer.
  -# Call psa_pake_input(operation, #PSA_PAKE_STEP_KEY_SHARE, ...) to provide
  the key share that was received from the peer.
  -# Depending on the algorithm additional calls to psa_pake_output() and
  psa_pake_input() might be necessary.
  -# Call psa_pake_get_implicit_key() for accessing the shared secret.

  Refer to the documentation of individual PAKE algorithm types (`PSA_ALG_XXX`
  values of type ::psa_algorithm_t such that #PSA_ALG_IS_PAKE(`alg`) is true)
  for more information.

  If an error occurs at any step after a call to psa_pake_setup(),
  the operation will need to be reset by a call to psa_pake_abort(). The
  application may call psa_pake_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_pake_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A call to psa_pake_abort().
  - A successful call to psa_pake_get_implicit_key().

  cipher_suite is not supported or not compatible with the PAKE
  algorithm and primitive.

  </details>

  **C implementation:** [psa_crypto.c:8760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8760)

  Source: [crypto_extra.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1611) · [crypto_extra.h:1681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1681)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_40c870e34674e78a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### PKCS and PBKDF2

These families derive key material according to the parameters of their format and derivation function.

| Arguments | Purpose and use |
| --- | --- |
| `password`, `plen`, `pwd`, `pwdlen`, `salt`, `saltlen`, `slen` | Password and salt with byte lengths are used for PBKDF2 or PKCS derivation. |
| `iterations`, `iteration_count`, `key_length`, `id` | Iterations sets the repetition count, and key_length the output byte length; PKCS#12 id selects key, IV or MAC derivation. |
| `ctx`, `mbedtls_md`, `md_type`, `md_alg`, `cipher_alg`, `cipher_type`, `mode` | Hash/cipher descriptors and mode select PKCS/PBKDF algorithms; ctx holds an HMAC context where required by the function. |
| `oid`, `pbe_params`, `data`, `datalen`, `len`, `output`, `output_size`, `output_len` | PBE takes algorithm parameters and input bytes; output has an explicit capacity, and output_len receives the written length. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14562)

  Translate PKCS#12 PBE algorithm OID into md_type and cipher_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14562):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pkcs12_pbe_alg(input_oid input_md_alg input_cipher_alg)
  ```

  **Macro-generated implementation:** [oid.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-912) · [macro body: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-95)

  Source: [oid.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L708) · [oid.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L718)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ae643aac34f909e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L23034)

  The PKCS#12 derivation function uses a password and a salt to produce pseudo-random bits for a particular "purpose".

  **Result:** 0 if successful, or a MD, BIGNUM type error.

  **Call shape [`mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L23034):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_derivation(input_data input_datalen input_pwd input_pwdlen input_salt input_saltlen input_mbedtls_md input_id input_iterations)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Depending on the given id, this function can produce an
  encryption/decryption key, an initialization vector or an
  integrity key.

  saltlen is 0.

  </details>

  **C implementation:** [pkcs12.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=en#line-326)

  Source: [pkcs12.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L150) · [pkcs12.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac5eef8187b9d5a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L16368)

  PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's

  **Result:** 0 if successful, or a MBEDTLS_ERR_XXX code

  **Call shape [`mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L16368):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe(input_pbe_params input_mode input_cipher_type input_md_type input_pwd input_pwdlen input_data input_len input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pwdlen is 0. No null terminator should be used.
  len + 1 bytes, rounded up to the block size of
  the block cipher identified by `pbe_params.`

  note: When encrypting, #MBEDTLS_CIPHER_PADDING_PKCS7 must
  be enabled at compile time.

  deprecated: This function is deprecated and will be removed in a
  future version of the library.
  Please use mbedtls_pkcs12_pbe_ext() instead.

  warning: When decrypting:
  - if #MBEDTLS_CIPHER_PADDING_PKCS7 is enabled at compile
  time, this function validates the CBC padding and returns
  #MBEDTLS_ERR_PKCS12_PASSWORD_MISMATCH if the padding is
  invalid. Note that this can help active adversaries
  attempting to brute-forcing the password. Note also that
  there is no guarantee that an invalid password will be
  detected (the chances of a valid padding with a random
  password are about 1/255).
  - if #MBEDTLS_CIPHER_PADDING_PKCS7 is disabled at compile
  time, this function does not validate the CBC padding.

  </details>

  **C implementation:** [pkcs12.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=en#line-132)

  Source: [pkcs12.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L44) · [pkcs12.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_056a5db5b155f26b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16338)

  PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's

  **Result:** 0 if successful, or a MBEDTLS_ERR_XXX code

  **Call shape [`mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16338):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe_ext(input_pbe_params input_mode input_cipher_type input_md_type input_pwd input_pwdlen input_data input_len input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pwdlen is 0. No null terminator should be used.
  len + 1 bytes, rounded up to the block size of
  the block cipher identified by `pbe_params.`

  warning: When decrypting:
  - This function validates the CBC padding and returns
  #MBEDTLS_ERR_PKCS12_PASSWORD_MISMATCH if the padding is
  invalid. Note that this can help active adversaries
  attempting to brute-forcing the password. Note also that
  there is no guarantee that an invalid password will be
  detected (the chances of a valid padding with a random
  password are about 1/255).

  </details>

  **C implementation:** [pkcs12.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=en#line-150)

  Source: [pkcs12.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L99) · [pkcs12.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97cea0fe14aa1a62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L14437)

  PKCS#5 PBES2 function

  **Result:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Call shape [`mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L14437):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2(input_pbe_params input_mode input_pwd input_pwdlen input_data input_datalen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  datalen + 1 bytes, rounded up to the block size of
  the block cipher identified by `pbe_params.`

  note: When encrypting, #MBEDTLS_CIPHER_PADDING_PKCS7 must
  be enabled at compile time.

  deprecated: This function is deprecated and will be removed in a
  future version of the library.
  Please use mbedtls_pkcs5_pbes2_ext() instead.

  warning: When decrypting:
  - if #MBEDTLS_CIPHER_PADDING_PKCS7 is enabled at compile
  time, this function validates the CBC padding and returns
  #MBEDTLS_ERR_PKCS5_PASSWORD_MISMATCH if the padding is
  invalid. Note that this can help active adversaries
  attempting to brute-forcing the password. Note also that
  there is no guarantee that an invalid password will be
  detected (the chances of a valid padding with a random
  password are about 1/255).
  - if #MBEDTLS_CIPHER_PADDING_PKCS7 is disabled at compile
  time, this function does not validate the CBC padding.

  </details>

  **C implementation:** [pkcs5.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-113)

  Source: [pkcs5.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L44) · [pkcs5.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd2377128106d3ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14468)

  PKCS#5 PBES2 function

  **Result:** 0 on success, or a MBEDTLS_ERR_XXX code if parsing or decryption fails.

  **Call shape [`mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14468):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2_ext(input_pbe_params input_mode input_pwd input_pwdlen input_data input_datalen input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  datalen + 1 bytes, rounded up to the block size of
  the block cipher identified by `pbe_params.`

  warning: When decrypting:
  - This function validates the CBC padding and returns
  #MBEDTLS_ERR_PKCS5_PASSWORD_MISMATCH if the padding is
  invalid. Note that this can help active adversaries
  attempting to brute-forcing the password. Note also that
  there is no guarantee that an invalid password will be
  detected (the chances of a valid padding with a random
  password are about 1/255).

  </details>

  **C implementation:** [pkcs5.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-129)

  Source: [pkcs5.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L92) · [pkcs5.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cfa6c3900830c5d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L19241)

  PKCS#5 PBKDF2 using HMAC

  **Result:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Call shape [`mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L19241):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac(input_ctx input_password input_plen input_salt input_slen input_iteration_count input_key_length input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Superseded by mbedtls_pkcs5_pbkdf2_hmac_ext().

  </details>

  **C implementation:** [pkcs5.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-358)

  Source: [pkcs5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L157) · [pkcs5.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_836d1228004f2c9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PBKDF2](https://en.wikipedia.org/wiki/PBKDF2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13315)

  PKCS#5 PBKDF2 using HMAC without using the HMAC context

  **Result:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Call shape [`mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13315):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac_ext(input_md_type input_password input_plen input_salt input_slen input_iteration_count input_key_length input_output)
  ```

  **C implementation:** [pkcs5.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-369)

  Source: [pkcs5.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L135) · [pkcs5.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec42a76d411adce3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: PBKDF2](https://en.wikipedia.org/wiki/PBKDF2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11625)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11625):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_self_test(input_verbose)
  ```

  <a id="worked-capi_b472d17fc095f685"></a>
  **LMX example · `mbedtls_pkcs5_self_test`**

  Run the PKCS5 self-test quietly.

  ```lm2
  int: verbose 0
  int: status crypto\mbedtls\mbedtls_pkcs5_self_test(verbose)
  int: passed status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation — source variants:** [pkcs5.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-399) · [pkcs5.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=en#line-460)

  Source: [pkcs5.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L185) · [pkcs5.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b472d17fc095f685).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
