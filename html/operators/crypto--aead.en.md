# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

AEAD encrypts a message and authenticates it. Additional data is authenticated while remaining visible. Detached variants keep the tag separate from the ciphertext; the corresponding combined variants store it with the encrypted message.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-aead"></a>
## Authenticated encryption

### AEGIS-128L

This family combines encrypt/decrypt, detached forms and key, nonce and tag size queries.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 16 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130)

  **LMX example:**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  Expected result — `32`.

  **Call shape [`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_abytes()
  ```

  **C implementation:** [aead_aegis128l.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-43)

  Source: [crypto_aead_aegis128l.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4ef88f9e4de8749e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6100)

  **Call shape [`crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6100):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-84)

  Source: [crypto_aead_aegis128l.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L48) · [aead_aegis128l.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb2f9da6d4c0f428).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578)

  **Call shape [`crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-128)

  Source: [crypto_aead_aegis128l.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L73) · [aead_aegis128l.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_234561cac11a3d0a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5843)

  **Call shape [`crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5843):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-61)

  Source: [crypto_aead_aegis128l.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L37) · [aead_aegis128l.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6aaebc68b25450fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5691)

  **Call shape [`crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5691):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-107)

  Source: [crypto_aead_aegis128l.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L60) · [aead_aegis128l.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7255e8edc44b6748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7135)

  **Call shape [`crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7135):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keybytes()
  ```

  <a id="worked-capi_2154608646f83f89"></a>
  **LMX example · `crypto_aead_aegis128l_keybytes`**

  How much space does a hexadecimal display of `crypto_aead_aegis128l_keybytes()` bytes take?

  ```lm2
  size_t: bytes crypto\libsodium\crypto_aead_aegis128l_keybytes()
  size_t: hexDigits bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_aegis128l.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-25)

  Source: [crypto_aead_aegis128l.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2154608646f83f89).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9086)

  **Call shape [`crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9086):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_keygen(input_k)
  ```

  **C implementation:** [aead_aegis128l.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-55)

  Source: [crypto_aead_aegis128l.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L85) · [aead_aegis128l.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis128l/aead_aegis128l.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de6a1d52380ed173).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7140)

  **Call shape [`crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7140):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  **C implementation:** [aead_aegis128l.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-49)

  Source: [crypto_aead_aegis128l.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fef71fa88ace208b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7145)

  **Call shape [`crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7145):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  **C implementation:** [aead_aegis128l.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-37)

  Source: [crypto_aead_aegis128l.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54ea105d344882e2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7150)

  **Call shape [`crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7150):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  **C implementation:** [aead_aegis128l.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-31)

  Source: [crypto_aead_aegis128l.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis128l.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c107613b09acc96d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="example-capi_4ef88f9e4de8749e"></a>
#### LMX example · `crypto_aead_aegis128l_abytes`

A record holds 100 data bytes and an AEGIS-128L authentication tag. Ask the library how many bytes the tag occupies.

```lm2
TaggedSize:
    return: size_t
    run:
        size_t: tagLength crypto\libsodium\crypto_aead_aegis128l_abytes()
        return: tagLength + 100
```

The 32-byte tag brings the total to 132 bytes, excluding any separate header fields.

[`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4ef88f9e4de8749e) · [Reference inputs](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L45) · [Call check](../../docs/core_catalog/bindings/base_libsodium.help.lm2#L57)

**Practical examples**

- [Verify a message with a keyed authentication tag](../../docs/core_catalog/bindings/help/base_libsodium.md#scenario-more_systems_sodium_authentication)

### AEGIS-256

Family functions use the matching key, nonce and tag sizes of the selected algorithm.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `npub`, `nsec` | Key k and nonce npub are 32 bytes each; pass NULL for nsec. A new message requires a new nonce for the same key. |
| `m`, `mlen`, `c`, `clen` | Encrypt reads m and writes c; decrypt reads c and writes m. Lengths are bytes. |
| `ad`, `adlen` | Additional data is authenticated and supplied unchanged for decrypt. |
| `mac`, `mlen_p`, `clen_p`, `maclen_p` | The MAC is 32 bytes. Combined form appends it to ciphertext; detached writes it separately to mac. Output pointers report written lengths. |

- [`crypto\crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7155)

  **Call shape [`crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7155):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_abytes()
  ```

  <a id="worked-capi_dc13ee77f628a020"></a>
  **LMX example · `crypto_aead_aegis256_abytes`**

  How much space does a hexadecimal display of `crypto_aead_aegis256_abytes()` bytes take?

  ```lm2
  size_t: bytes crypto\libsodium\crypto_aead_aegis256_abytes()
  size_t: hexDigits bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_aegis256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-43)

  Source: [crypto_aead_aegis256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dc13ee77f628a020).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6115)

  **Call shape [`crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6115):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-84)

  Source: [crypto_aead_aegis256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L48) · [aead_aegis256.c:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_814b28e26d3a9c7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5594)

  **Call shape [`crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5594):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-128)

  Source: [crypto_aead_aegis256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L73) · [aead_aegis256.c:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_117aacd77d669751).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5859)

  **Call shape [`crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5859):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-61)

  Source: [crypto_aead_aegis256.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L37) · [aead_aegis256.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_08e00cdf68ae9da6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5710)

  **Call shape [`crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5710):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-107)

  Source: [crypto_aead_aegis256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L60) · [aead_aegis256.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_020973d48fb59b38).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7160)

  **Call shape [`crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7160):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keybytes()
  ```

  **C implementation:** [aead_aegis256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-25)

  Source: [crypto_aead_aegis256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c0408165a18996b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9106)

  **Call shape [`crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9106):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_keygen(input_k)
  ```

  **C implementation:** [aead_aegis256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-55)

  Source: [crypto_aead_aegis256.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L85) · [aead_aegis256.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aegis256/aead_aegis256.c#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_729726f8cfa5fa76).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7165)

  **Call shape [`crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7165):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  **C implementation:** [aead_aegis256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-49)

  Source: [crypto_aead_aegis256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_50180cee47645ce1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170)

  **Call shape [`crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_npubbytes()
  ```

  **C implementation:** [aead_aegis256.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-37)

  Source: [crypto_aead_aegis256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_51feb6f7f1474102).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Call shape [`crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  **C implementation:** [aead_aegis256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-31)

  Source: [crypto_aead_aegis256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aegis256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9941f525f490b834).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### GCM and CCM

State associates the key, nonce and additional data with the encrypted message.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `ctx_`, `cipher`, `key`, `keybits`, `k` | The context holds the key and GCM/CCM state; keybits is bits. Libsodium AES256-GCM takes a 32-byte key k. |
| `iv`, `iv_len`, `npub`, `nsec` | IV/nonce has an explicit length; libsodium AES256-GCM uses npub[12] and nsec = NULL. CCM takes a nonce of 7…13 bytes. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length` | Libsodium distinguishes plaintext m and ciphertext c; Mbed TLS always reads input and writes output in the direction selected by mode. Lengths are bytes. |
| `ad`, `adlen`, `ad_len`, `add`, `add_len`, `total_ad_len`, `plaintext_len` | Additional data is authenticated. Incremental CCM takes total additional-data and message lengths before processing chunks. |
| `tag`, `tag_len`, `mac` | Detached form passes the tag/MAC separately. GCM takes a tag of 4…16 bytes; CCM takes 4, 6, 8, 10, 12, 14 or 16. |
| `output_size`, `output_length`, `output_len`, `mlen_p`, `clen_p`, `maclen_p` | Destination capacity limits writing; output pointers receive actual lengths. With incremental decrypt, finish tag verification before using plaintext. |
| `input_len`, `input_length` | Input byte count for the current CCM/GCM update call. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Call shape [`crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_abytes()
  ```

  **C implementation:** [aead_aes256gcm.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-27)

  Source: [crypto_aead_aes256gcm.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_44903bc0a496862b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3273)

  -- Precomputation interface --

  **Call shape [`crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L3273):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-100) · [aead_aes256gcm_aesni.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-720) · [aead_aes256gcm_armcrypto.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-772)

  Source: [crypto_aead_aes256gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L115) · [crypto_aead_aes256gcm.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1a782b1d1592e1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6130)

  **Call shape [`crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6130):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-90) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-989) · [aead_aes256gcm_armcrypto.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1041)

  Source: [crypto_aead_aes256gcm.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L79) · [aead_aes256gcm_aesni.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_452a85bc83404297).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L6072)

  **Call shape [`crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L6072):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-141) · [aead_aes256gcm_aesni.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-943) · [aead_aes256gcm_armcrypto.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-995)

  Source: [crypto_aead_aes256gcm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55449e33353daba1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5610)

  **Call shape [`crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5610):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-79) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-966) · [aead_aes256gcm_armcrypto.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1018)

  Source: [crypto_aead_aes256gcm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L104) · [aead_aes256gcm_aesni.c:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7e54e538c7886dba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5490)

  **Call shape [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5490):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-130) · [aead_aes256gcm_aesni.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-898) · [aead_aes256gcm_armcrypto.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-950)

  Source: [crypto_aead_aes256gcm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_350e1a52217d7469).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5875)

  **Call shape [`crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5875):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-69) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-779) · [aead_aes256gcm_armcrypto.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-831)

  Source: [crypto_aead_aes256gcm.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L67) · [aead_aes256gcm_aesni.c:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d467006fe7aaf24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5949)

  **Call shape [`crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5949):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-119) · [aead_aes256gcm_aesni.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-819) · [aead_aes256gcm_armcrypto.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-871)

  Source: [crypto_aead_aes256gcm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2750d89a355efd84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5729)

  **Call shape [`crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5729):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-58) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-797) · [aead_aes256gcm_armcrypto.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-849)

  Source: [crypto_aead_aes256gcm.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L91) · [aead_aes256gcm_aesni.c:797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c#L797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b464d8ca7acf549c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5814)

  **Call shape [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5814):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-107) · [aead_aes256gcm_aesni.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-737) · [aead_aes256gcm_armcrypto.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-789)

  Source: [crypto_aead_aes256gcm.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_34de0f0bf802107f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L7092)

  **Call shape [`crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L7092):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_is_available()
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-152) · [aead_aes256gcm_aesni.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-1011) · [aead_aes256gcm_armcrypto.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1063)

  Source: [crypto_aead_aes256gcm.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d1efa0bec8bfba28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Call shape [`crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  **C implementation:** [aead_aes256gcm.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-9)

  Source: [crypto_aead_aes256gcm.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5337de51a218b22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9126)

  **Call shape [`crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9126):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_keygen(input_k)
  ```

  **C implementation:** [aead_aes256gcm.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-45)

  Source: [crypto_aead_aes256gcm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L172) · [aead_aes256gcm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/aes256gcm/aead_aes256gcm.c#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5add172d04cf8753).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Call shape [`crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7190):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  **C implementation:** [aead_aes256gcm.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-39)

  Source: [crypto_aead_aes256gcm.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_12161dbaef549de4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Call shape [`crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  **C implementation:** [aead_aes256gcm.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-21)

  Source: [crypto_aead_aes256gcm.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b00bbf2c9a875b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200)

  **Call shape [`crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  **C implementation:** [aead_aes256gcm.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-15)

  Source: [crypto_aead_aes256gcm.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e5cf7986cad45b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205)

  **Call shape [`crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205):**

  ```lm2
  crypto\libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  **C implementation:** [aead_aes256gcm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-33)

  Source: [crypto_aead_aes256gcm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_aes256gcm.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f87534e6d17b012).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Advanced Encryption Standard](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16633)

  This function performs a CCM authenticated decryption of a buffer.

  **Result:** `0` on success. This indicates that the message is authentic.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape [`mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16633):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  **C implementation:** [ccm.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-633)

  Source: [ccm.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L228) · [ccm.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c379d272b1dbe832).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16694)

  This function encrypts a buffer using CCM.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16694):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tag = `output` + `length`, and make sure that the
  output buffer is at least `length` + `tag_len` wide.

  note: The tag is written to a separate buffer. To concatenate
  the `tag` with the `output`, as done in  RFC-3610:
  Counter with CBC-MAC (CCM) , use

  </details>

  **C implementation:** [ccm.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-572)

  Source: [ccm.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L137) · [ccm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L173)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5daeae7aa31bec4a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16595)

  This function finishes the CCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16595):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_finish(input_ctx input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It wraps up the CCM stream, and generates the
  tag. The tag can have a maximum length of 16 Bytes.

  ctx is in an invalid state,
  invalid value of `tag_len`,
  the total amount of additional data passed to
  mbedtls_ccm_update_ad() was lower than the total length of
  additional data `total_ad_len` passed to
  mbedtls_ccm_set_lengths(),
  the total amount of input data passed to
  mbedtls_ccm_update() was lower than the plaintext length
  plaintext_len passed to mbedtls_ccm_set_lengths().

  note: This function is not implemented in Mbed TLS yet.

  </details>

  **C implementation:** [ccm.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-474)

  Source: [ccm.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L478) · [ccm.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_856a34175481d6ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24521)

  This function releases and clears the specified CCM context and underlying cipher sub-context.

  **Call shape [`mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24521):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [ccm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-100)

  Source: [ccm.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L97) · [ccm.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_826438a1c0b8076c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24528)

  This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().

  **Call shape [`mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24528):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ccm.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-47)

  Source: [ccm.c:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L44) · [ccm.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4fe0f6b5c9a82b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11527)

  The CCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11527):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_self_test(input_verbose)
  ```

  <a id="worked-capi_9f830c39cb741946"></a>
  **LMX example · `mbedtls_ccm_self_test`**

  Run the CCM self-test quietly.

  ```lm2
  int: verbose 0
  int: status crypto\mbedtls\mbedtls_ccm_self_test(verbose)
  int: passed status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [ccm.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-694)

  Source: [ccm.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L513) · [ccm.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f830c39cb741946).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L16738)

  This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L16738):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_set_lengths(input_ctx input_total_ad_len input_plaintext_len input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function and mbedtls_ccm_starts() must be called
  before calling mbedtls_ccm_update_ad() or
  mbedtls_ccm_update(). This function can be called before
  or after mbedtls_ccm_starts().

  ctx is in an invalid state,
  total_ad_len is greater than `0xFF00.`

  note: This function is not implemented in Mbed TLS yet.

  </details>

  **C implementation:** [ccm.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-262)

  Source: [ccm.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L344) · [ccm.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cfa8cb4694051493).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16576)

  This function initializes the CCM context set in the ctx parameter and sets the encryption key.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16576):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **C implementation:** [ccm.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-52)

  Source: [ccm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L110) · [ccm.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_71af5f67150fa318).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16657)

  This function performs a CCM* authenticated decryption of a buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape [`mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16657):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: When using this function in a variable tag length context,
  the tag length has to be decoded from `iv` and passed to
  this function as `tag_len.` (`tag` needs to be adjusted
  accordingly.)

  warning: Passing `0` as `tag_len` means that the message is nos
  longer authenticated.

  </details>

  **C implementation:** [ccm.c:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-622)

  Source: [ccm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L265) · [ccm.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L305)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_851434f41b570862).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16717)

  This function encrypts a buffer using CCM*.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16717):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_star_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  tag = `output` + `length`, and make sure that the
  output buffer is at least `length` + `tag_len` wide.

  Authenticated encryption

  note: The tag is written to a separate buffer. To concatenate
  the `tag` with the `output`, as done in  RFC-3610:
  Counter with CBC-MAC (CCM) , use
  note: When using this function in a variable tag length context,
  the tag length has to be encoded into the `iv` passed to
  this function.

  warning: Passing `0` as `tag_len` means that the message is no
  longer authenticated.

  </details>

  **C implementation:** [ccm.c:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-562)

  Source: [ccm.c:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ccm.c#L559) · [ccm.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L179)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ecfd0bf9d5951bd4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16558)

  This function starts a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16558):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function and mbedtls_ccm_set_lengths() must be called
  before calling mbedtls_ccm_update_ad() or
  mbedtls_ccm_update(). This function can be called before
  or after mbedtls_ccm_set_lengths().

  ctx is in an invalid state,
  mode is invalid,
  iv_len is invalid (lower than `7` or greater than
  13).

  note: This function is not implemented in Mbed TLS yet.

  </details>

  **C implementation:** [ccm.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-224)

  Source: [ccm.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L311) · [ccm.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d05edd02ef10b834).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16537)

  This function feeds an input buffer into an ongoing CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16537):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update(input_ctx input_input input_input_len input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You may call this function zero, one or more times
  to pass successive parts of the input: the plaintext to
  encrypt, or the ciphertext (not including the tag) to
  decrypt. After the last part of the input, call
  mbedtls_ccm_finish(). The lengths `input_len` of the
  data parts should eventually add up exactly to the
  plaintext length `plaintext_len` passed to
  mbedtls_ccm_set_lengths().

  This function may produce output in one of the following
  ways:
  - Immediate output: the output length is always equal
  to the input length.
  - Buffered output: except for the last part of input data,
  the output consists of a whole number of 16-byte blocks.
  If the total input length so far (not including
  associated data) is 16 \* *B* + *A* with *A* < 16 then
  the total output length is 16 \* *B*.
  For the last part of input data, the output length is
  equal to the input length plus the number of bytes (*A*)
  buffered in the previous call to the function (if any).
  The function uses the plaintext length
  plaintext_len passed to mbedtls_ccm_set_lengths()
  to detect the last part of input data.

  In particular:
  - It is always correct to call this function with
  output_size >= `input_len` + 15.
  - If `input_len` is a multiple of 16 for all the calls
  to this function during an operation (not necessary for
  the last one) then it is correct to use `output_size`
  =`input_len.`

  ctx is in an invalid state,
  total input length too long,
  or `output_size` too small.

  note: This function is not implemented in Mbed TLS yet.

  </details>

  **C implementation:** [ccm.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-360)

  Source: [ccm.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L410) · [ccm.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7036f913bdf43220).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16510)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16510):**

  ```lm2
  crypto\mbedtls\mbedtls_ccm_update_ad(input_ctx input_ad input_ad_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You may call this function zero, one or more times
  to pass successive parts of the additional data. The
  lengths `ad_len` of the data parts should eventually add
  up exactly to the total length of additional data
  total_ad_len passed to mbedtls_ccm_set_lengths(). You
  may not call this function after calling
  mbedtls_ccm_update().

  ad may be `NULL.`

  ctx is in an invalid state,
  total input length too long.

  note: This function is not implemented in Mbed TLS yet.

  </details>

  **C implementation:** [ccm.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-291)

  Source: [ccm.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L376) · [ccm.h:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ccm.h#L406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b79ba3582d6c43b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18893)

  This function performs a GCM authenticated decryption of a buffer.

  **Result:** `0` if successful and authenticated.
  #MBEDTLS_ERR_GCM_AUTH_FAILED if the tag does not match.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the decryption
  failed.

  **Call shape [`mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L18893):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_add input_add_len input_tag input_tag_len input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The output buffer `output` can be the same as the input
  buffer `input.` If `output` is greater than `input`, they
  cannot overlap. Implementations which require
  MBEDTLS_GCM_ALT to be enabled may not provide support for
  overlapping buffers.

  </details>

  **C implementation:** [gcm.c:738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-738)

  Source: [gcm.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L177) · [gcm.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L212)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4303ee9c141970c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L18808)

  This function performs GCM encryption or decryption of a buffer.

  **Result:** `0` if the encryption or decryption was performed
  successfully. Note that in #MBEDTLS_GCM_DECRYPT mode,
  this does not indicate that the data is authentic.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the encryption
  or decryption failed.

  **Call shape [`mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L18808):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_crypt_and_tag(input_ctx input_mode input_length input_iv input_iv_len input_add input_add_len input_input input_output input_tag_len input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The output buffer `output` can be the same as the input
  buffer `input.` If `output` is greater than `input`, they
  cannot overlap.

  warning: When this function performs a decryption, it outputs the
  authentication tag and does not verify that the data is
  authentic. You should use this function to perform encryption
  only. For decryption, use mbedtls_gcm_auth_decrypt() instead.

  </details>

  **C implementation:** [gcm.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-703)

  Source: [gcm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L115) · [gcm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ed280348cacf334).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18856)

  This function finishes the GCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  invalid value of `tag_len`,
  or `output_size` too small.

  **Call shape [`mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18856):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_finish(input_ctx input_output input_output_size input_output_length input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It wraps up the GCM stream, and generates the
  tag. The tag can have a maximum length of 16 Bytes.

  </details>

  **C implementation:** [gcm.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-650)

  Source: [gcm.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L323) · [gcm.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cddac87033a31018).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24846)

  This function clears a GCM context and the underlying cipher sub-context.

  **Call shape [`mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L24846):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_free(input_ctx)
  ```

  **C implementation:** [gcm.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-770)

  Source: [gcm.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L361) · [gcm.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_47c86a9f37bfd538).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24853)

  This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().

  **Call shape [`mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L24853):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function does not bind the GCM context to a particular
  cipher, nor set the key. For this purpose, use
  mbedtls_gcm_setkey().

  Initialize a context

  </details>

  **C implementation:** [gcm.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-53)

  Source: [gcm.c:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L50) · [gcm.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_874d116791a59263).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11583)

  The GCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11583):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_self_test(input_verbose)
  ```

  **C implementation:** [gcm.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-1017)

  Source: [gcm.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L372) · [gcm.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0ce30c2fc301d50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18827)

  This function associates a GCM context with a cipher algorithm and a key.

  **Result:** `0` on success.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18827):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **C implementation:** [gcm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-162)

  Source: [gcm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L94) · [gcm.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93a2e4d9f1081363).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18765)

  This function starts a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18765):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  **C implementation:** [gcm.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-377)

  Source: [gcm.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L223) · [gcm.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f0a323bc9ba28e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L18746)

  This function feeds an input buffer into an ongoing GCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  total input length too long,
  unsupported input/output buffer overlap detected,
  or `output_size` too small.

  **Call shape [`mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L18746):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update(input_ctx input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You may call this function zero, one or more times
  to pass successive parts of the input: the plaintext to
  encrypt, or the ciphertext (not including the tag) to
  decrypt. After the last part of the input, call
  mbedtls_gcm_finish().

  This function may produce output in one of the following
  ways:
  - Immediate output: the output length is always equal
  to the input length.
  - Buffered output: the output consists of a whole number
  of 16-byte blocks. If the total input length so far
  (not including associated data) is 16 \* *B* + *A*
  with *A* < 16 then the total output length is 16 \* *B*.

  In particular:
  - It is always correct to call this function with
  output_size >= `input_length` + 15.
  - If `input_length` is a multiple of 16 for all the calls
  to this function during an operation, then it is
  correct to use `output_size` = `input_length.`

  note: The output buffer `output` can be the same as the input
  buffer `input.` If `output` is greater than `input`, they
  cannot overlap. Implementations which require
  MBEDTLS_GCM_ALT to be enabled may not provide support for
  overlapping buffers.

  </details>

  **C implementation:** [gcm.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-564)

  Source: [gcm.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L265) · [gcm.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91f74ad023313bd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18719)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18719):**

  ```lm2
  crypto\mbedtls\mbedtls_gcm_update_ad(input_ctx input_add input_add_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function after mbedtls_gcm_starts() to pass
  the associated data. If the associated data is empty,
  you do not need to call this function. You may not
  call this function after calling mbedtls_cipher_update().

  add may be `NULL.`

  mbedtls_gcm_context::buf contains the partial state of the computation of
  the authentication tag.
  mbedtls_gcm_context::add_len and mbedtls_gcm_context::len indicate
  different stages of the computation:
  * len == 0 && add_len == 0:      initial state
  * len == 0 && add_len % 16 != 0: the first `add_len % 16` bytes have
  a partial block of AD that has been
  xored in but not yet multiplied in.
  * len == 0 && add_len % 16 == 0: the authentication tag is correct if
  the data ends now.
  * len % 16 != 0:                 the first `len % 16` bytes have
  a partial block of ciphertext that has
  been xored in but not yet multiplied in.
  * len > 0 && len % 16 == 0:      the authentication tag is correct if
  the data ends now.

  </details>

  **C implementation:** [gcm.c:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-467)

  Source: [gcm.c:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/gcm.c#L450) · [gcm.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/gcm.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b97311855f4c5ba).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### ChaCha20-Poly1305 and XChaCha20-Poly1305

Encryption and tag verification use the same selected variant and nonce format.

| Arguments | Purpose and use |
| --- | --- |
| `k`, `key`, `npub`, `n`, `nonce`, `nsec` | The key is 32 bytes. Nonces are 8 bytes for ChaCha20-Poly1305, 12 for IETF and 24 for XChaCha20; Mbed TLS uses 12. In libsodium, nsec = NULL. |
| `m`, `mlen`, `c`, `clen`, `input`, `output`, `length`, `len` | Encrypt transforms plaintext m into c; decrypt reverses it. Mbed TLS reads input and writes output according to mode. All lengths are bytes. |
| `ad`, `adlen`, `aad`, `aad_len` | Additional data is authenticated with the message; decrypt requires the same bytes. |
| `mac`, `tag`, `maclen_p`, `mlen_p`, `clen_p` | The tag/MAC is 16 bytes. Combined stores it with ciphertext, while detached passes it separately; length pointers receive result sizes. |
| `ctx`, `mode` | The Mbed TLS context goes through setkey → starts → update_aad → update → finish. Use decrypt output after tag verification. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7210)

  **Call shape [`crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7210):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-387)

  Source: [crypto_aead_chacha20poly1305.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec6b500cab4b0b8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6145)

  **Call shape [`crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6145):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-218)

  Source: [crypto_aead_chacha20poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L128) · [aead_chacha20poly1305.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b7373d84e33805e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5626)

  **Call shape [`crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5626):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-167)

  Source: [crypto_aead_chacha20poly1305.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L153) · [aead_chacha20poly1305.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00a8cb4abd18f3be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5891)

  **Call shape [`crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5891):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-61)

  Source: [crypto_aead_chacha20poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L116) · [aead_chacha20poly1305.c:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ceba091c0f8ab8aa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5748)

  **Call shape [`crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5748):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-21)

  Source: [crypto_aead_chacha20poly1305.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L140) · [aead_chacha20poly1305.c:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ca1f5f2c43f85f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7215)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7215):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-351)

  Source: [crypto_aead_chacha20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e07036557a8bbd2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6160)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6160):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-303)

  Source: [crypto_aead_chacha20poly1305.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L52) · [aead_chacha20poly1305.c:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cd0e8b1931f5a43c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5642)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5642):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-248)

  Source: [crypto_aead_chacha20poly1305.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L77) · [aead_chacha20poly1305.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c57a7db260736bf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5907)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5907):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-136)

  Source: [crypto_aead_chacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L40) · [aead_chacha20poly1305.c:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cedb5d10010128c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5767)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5767):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-92)

  Source: [crypto_aead_chacha20poly1305.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L64) · [aead_chacha20poly1305.c:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3f177981f2947abb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7221)

  -- IETF ChaCha20-Poly1305 construction with a 96-bit nonce and a 32-bit internal counter --

  **Call shape [`crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7221):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-333)

  Source: [crypto_aead_chacha20poly1305.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L14) · [crypto_aead_chacha20poly1305.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4760d4992a0c11b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9166)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9166):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-363)

  Source: [crypto_aead_chacha20poly1305.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L89) · [aead_chacha20poly1305.c:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ef5575b85e0ed58f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7226)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7226):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  **C implementation:** [aead_chacha20poly1305.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-357)

  Source: [crypto_aead_chacha20poly1305.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0acf9f8bb81a184e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7231)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7231):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-339)

  Source: [crypto_aead_chacha20poly1305.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e5b66c71123bc8d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7236)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7236):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-345)

  Source: [crypto_aead_chacha20poly1305.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_52eb74c033f5628e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7242)

  -- Original ChaCha20-Poly1305 construction with a 64-bit nonce and a 64-bit internal counter --

  **Call shape [`crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7242):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  <a id="worked-capi_aba3d3ddede0c026"></a>
  **LMX example · `crypto_aead_chacha20poly1305_keybytes`**

  How much space does a hexadecimal display of `crypto_aead_chacha20poly1305_keybytes()` bytes take?

  ```lm2
  size_t: bytes crypto\libsodium\crypto_aead_chacha20poly1305_keybytes()
  size_t: hexDigits bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_chacha20poly1305.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-369)

  Source: [crypto_aead_chacha20poly1305.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L92) · [crypto_aead_chacha20poly1305.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aba3d3ddede0c026).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9146)

  **Call shape [`crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9146):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-399)

  Source: [crypto_aead_chacha20poly1305.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L165) · [aead_chacha20poly1305.c:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/chacha20poly1305/aead_chacha20poly1305.c#L398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8c3d884aa974354e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7247)

  **Call shape [`crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7247):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [aead_chacha20poly1305.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-393)

  Source: [crypto_aead_chacha20poly1305.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32a4e02e87c4643f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7252)

  **Call shape [`crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7252):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-375)

  Source: [crypto_aead_chacha20poly1305.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5ebb345bc12dc41d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7257)

  **Call shape [`crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7257):**

  ```lm2
  crypto\libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-381)

  Source: [crypto_aead_chacha20poly1305.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_chacha20poly1305.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5016d86443e6d096).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7262)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7262):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-248)

  Source: [crypto_aead_xchacha20poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7806ee22f48ef193).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6175)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6175):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-200)

  Source: [crypto_aead_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L48) · [aead_xchacha20poly1305.c:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e1ebe79f80a49c2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5658)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5658):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-176)

  Source: [crypto_aead_xchacha20poly1305.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L73) · [aead_xchacha20poly1305.c:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6696d433f10c6184).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5923)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5923):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-148)

  Source: [crypto_aead_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L36) · [aead_xchacha20poly1305.c:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_428380fd298fb245).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5786)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5786):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-122)

  Source: [crypto_aead_xchacha20poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L60) · [aead_xchacha20poly1305.c:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_43e86c805b324b8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7267)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7267):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-230)

  Source: [crypto_aead_xchacha20poly1305.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_736ce6f9652cffca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9186)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9186):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-260)

  Source: [crypto_aead_xchacha20poly1305.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L85) · [aead_xchacha20poly1305.c:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c#L259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_163470819bd10f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7272)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7272):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-254)

  Source: [crypto_aead_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7476a5909975ffaf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7277)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7277):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-236)

  Source: [crypto_aead_xchacha20poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c997018cc8004543).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7282)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7282):**

  ```lm2
  crypto\libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-242)

  Source: [crypto_aead_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_aead_xchacha20poly1305.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9e9751b53d527f68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5549)

  **Call shape [`crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5549):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-19)

  Source: [crypto_secretbox_xchacha20poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L49) · [secretbox_xchacha20poly1305.c:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90adee2b03990c5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5051)

  **Call shape [`crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5051):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-75)

  Source: [crypto_secretbox_xchacha20poly1305.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L33) · [secretbox_xchacha20poly1305.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_acbaf4d945e6004a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8396)

  **Call shape [`crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8396):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-159)

  Source: [crypto_secretbox_xchacha20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec2818a1186acc56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8401)

  **Call shape [`crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8401):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-171)

  Source: [crypto_secretbox_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6f81f4e6582f5ed2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8406)

  **Call shape [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8406):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-177)

  Source: [crypto_secretbox_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_05d0d678723038d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8411)

  **Call shape [`crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8411):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-165)

  Source: [crypto_secretbox_xchacha20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2da6d858905c496d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4649)

  **Call shape [`crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4649):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-89)

  Source: [crypto_secretbox_xchacha20poly1305.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L58) · [secretbox_xchacha20poly1305.c:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c378a6708ba4044e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5235)

  **Call shape [`crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5235):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-144)

  Source: [crypto_secretbox_xchacha20poly1305.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xchacha20poly1305.h#L41) · [secretbox_xchacha20poly1305.c:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b91931ceab6b49a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L5063)

  **Call shape [`crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L5063):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-8)

  Source: [crypto_secretbox_xsalsa20poly1305.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L34) · [secretbox_xsalsa20poly1305.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_04f9902e451073bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8417)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8417):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-70)

  Source: [crypto_secretbox_xsalsa20poly1305.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L53) · [crypto_secretbox_xsalsa20poly1305.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a00a65d01672793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8422)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8422):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-52)

  Source: [crypto_secretbox_xsalsa20poly1305.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30b06352fbb6d978).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9687)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9687):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-88)

  Source: [crypto_secretbox_xsalsa20poly1305.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L50) · [secretbox_xsalsa20poly1305.c:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7d1155d5b06310e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8427)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8427):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-76)

  Source: [crypto_secretbox_xsalsa20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6290ff64d5d84300).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8432)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8432):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-82)

  Source: [crypto_secretbox_xsalsa20poly1305.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de64e3701bbda3a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8437)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8437):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-58)

  Source: [crypto_secretbox_xsalsa20poly1305.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ffb4bf0d877aebc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L5247)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L5247):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-27)

  Source: [crypto_secretbox_xsalsa20poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L42) · [secretbox_xsalsa20poly1305.c:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c#L27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df53f2eedb95e476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8442)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8442):**

  ```lm2
  crypto\libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-64)

  Source: [crypto_secretbox_xsalsa20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox_xsalsa20poly1305.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21db877a58a73f53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Poly1305](https://en.wikipedia.org/wiki/Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16876)

  This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED
  if the data was not authentic.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16876):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_auth_decrypt(input_ctx input_length input_nonce input_aad input_aad_len input_tag input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_chachapoly_setkey().

  note: Before using this function, you must set the key with

  </details>

  **C implementation:** [chachapoly.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-300)

  Source: [chachapoly.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L300) · [chachapoly.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L328)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1bb3fc667f9c8c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16908)

  This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16908):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_encrypt_and_tag(input_ctx input_length input_nonce input_aad input_aad_len input_input input_output input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_chachapoly_setkey().

  note: Before using this function, you must set the key with
  warning: You must never use the same nonce twice with the same key.
  This would void any confidentiality and authenticity
  guarantees for the messages encrypted with the same nonce
  and key.

  </details>

  **C implementation:** [chachapoly.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-286)

  Source: [chachapoly.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L259) · [chachapoly.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bca474ceb7b98998).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16945)

  This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16945):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_finish(input_ctx input_mac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Decryption with the piecewise API is discouraged, see the
  warning on `mbedtls_chachapoly_init`().

  </details>

  **C implementation:** [chachapoly.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-213)

  Source: [chachapoly.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L240) · [chachapoly.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c33ca3b1bc59eabc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L24556)

  This function releases and clears the specified ChaCha20-Poly1305 context.

  **Call shape [`mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L24556):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_free(input_ctx)
  ```

  **C implementation:** [chachapoly.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-82)

  Source: [chachapoly.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L106) · [chachapoly.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e1d6ef8e16f58108).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L24562)

  This function initializes the specified ChaCha20-Poly1305 context.

  **Call shape [`mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L24562):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It must be the first API called before using
  the context. It must be followed by a call to
  mbedtls_chachapoly_setkey() before any operation can be
  done, and to `mbedtls_chachapoly_free`() once all
  operations with that context have been finished.

  In order to encrypt or decrypt full messages at once, for
  each message you should make a single call to
  mbedtls_chachapoly_crypt_and_tag() or
  mbedtls_chachapoly_auth_decrypt().

  In order to encrypt messages piecewise, for each
  message you should make a call to
  mbedtls_chachapoly_starts(), then 0 or more calls to
  mbedtls_chachapoly_update_aad(), then 0 or more calls to
  mbedtls_chachapoly_update(), then one call to
  mbedtls_chachapoly_finish().

  mbedtls_chachapoly_update_aad() as above,
  - call `mbedtls_chachapoly_update`() multiple times and
  ensure its output (the plaintext) is NOT used in any other
  way than placing it in temporary storage at this point,
  - call `mbedtls_chachapoly_finish`() to compute the
  authentication tag and compared it in constant time to the
  tag received with the ciphertext.

  If the tags are not equal, you must immediately discard
  all previous outputs of `mbedtls_chachapoly_update`(),
  otherwise you can now safely use the plaintext.

  warning: Decryption with the piecewise API is discouraged! Always
  use `mbedtls_chachapoly_auth_decrypt`() when possible!

  If however this is not possible because the data is too
  large to fit in memory, you need to:

  - call `mbedtls_chachapoly_starts`() and (if needed)

  </details>

  **C implementation:** [chachapoly.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-72)

  Source: [chachapoly.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L62) · [chachapoly.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0df41f23fb91b4ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11541)

  The ChaCha20-Poly1305 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11541):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_self_test(input_verbose)
  ```

  **C implementation:** [chachapoly.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-436)

  Source: [chachapoly.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L338) · [chachapoly.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7fbceb1925cdd5a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16825)

  This function sets the ChaCha20-Poly1305 symmetric encryption key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16825):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_setkey(input_ctx input_key)
  ```

  **C implementation:** [chachapoly.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-96)

  Source: [chachapoly.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L115) · [chachapoly.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fc8ba7588a1e548d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16810)

  This function starts a ChaCha20-Poly1305 encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16810):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_starts(input_ctx input_nonce input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: You must never use the same nonce twice with the same key.
  This would void any confidentiality and authenticity
  guarantees for the messages encrypted with the same nonce
  and key.

  note: If the context is being used for AAD only (no data to
  encrypt or decrypt) then `mode` can be set to any value.

  warning: Decryption with the piecewise API is discouraged, see the
  warning on `mbedtls_chachapoly_init`().

  </details>

  **C implementation:** [chachapoly.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-106)

  Source: [chachapoly.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L129) · [chachapoly.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90086349242cccab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L16930)

  Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `len` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L16930):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update(input_ctx input_len input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The direction (encryption or decryption) depends on the
  mode that was given when calling
  mbedtls_chachapoly_starts().

  You may call this function multiple times to process
  an arbitrary amount of data. It is permitted to call
  this function 0 times, if no data is to be encrypted
  or decrypted.

  warning: Decryption with the piecewise API is discouraged, see the
  warning on `mbedtls_chachapoly_init`().

  </details>

  **C implementation:** [chachapoly.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-158)

  Source: [chachapoly.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L201) · [chachapoly.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_62921816204578c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L16844)

  This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA
  if `ctx` or `aad` are NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operations has not been started or has been
  finished, or if the AAD has been finished.

  **Call shape [`mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L16844):**

  ```lm2
  crypto\mbedtls\mbedtls_chachapoly_update_aad(input_ctx input_aad input_aad_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The Additional Authenticated Data (AAD), also called
  Associated Data (AD) is only authenticated but not
  encrypted nor included in the encrypted output. It is
  usually transmitted separately from the ciphertext or
  computed locally by each party.

  mbedtls_chachapoly_update().

  You may call this function multiple times to process
  an arbitrary amount of AAD. It is permitted to call
  this function 0 times, if no AAD is used.

  This function cannot be called any more if data has
  been processed by `mbedtls_chachapoly_update`(),
  or if the context has been finished.

  note: This function is called before data is encrypted/decrypted.
  I.e. call this function to process the AAD before calling
  warning: Decryption with the piecewise API is discouraged, see the
  warning on `mbedtls_chachapoly_init`().

  </details>

  **C implementation:** [chachapoly.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-145)

  Source: [chachapoly.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L158) · [chachapoly.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/chachapoly.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ba54ff7fcc024c7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Shared AEAD context

Set the key, nonce and lengths, then provide additional data and message chunks and finish with tag verification.

| Arguments | Purpose and use |
| --- | --- |
| Monocypher: `ctx`, `key`, `nonce` | Key is 32 bytes; init_djb/init_ietf/init_x takes an 8/12/24-byte nonce. Lock/unlock uses a 24-byte nonce; ctx retains state between write/read calls. |
| `plain_text`, `cipher_text`, `text_size`, `mac` | Lock/write reads plaintext, writes the same number of ciphertext bytes and MAC[16]; unlock/read checks the MAC and recovers plaintext. |
| `ad`, `ad_size`, `additional_data`, `additional_data_length` | Additional data is authenticated without encryption; its length is bytes. |
| PSA: `operation`, `alg`, `key`, `nonce`, `nonce_length` | Operation holds incremental AEAD state; alg selects the scheme, and key is a PSA key ID. Nonce has a byte length. |
| `plaintext`, `ciphertext`, `input`, `output`, `plaintext_size`, `ciphertext_size`, `output_size` | PSA encrypt/decrypt takes data and destination capacity; update reads input and writes output. Separate lengths report consumed or produced bytes. |
| `tag`, `tag_size`, `tag_length`, `m`, `mlen`, `c`, `clen`, `n`, `k` | PSA finish/verify passes a separate tag. Libsodium secretbox uses plaintext m, ciphertext c, nonce n and key k; its size functions specify buffer sizes. |
| `ad_length`, `plaintext_length`, `ciphertext_length`, `input_length`, `output_length`, `nonce_size` | `set_lengths` takes total additional-data and message lengths. `input_length` is the next chunk length; output `*_length` pointers receive bytes written. In one-shot calls, the input length is a value and the output length is a pointer. `nonce_size` is the capacity of the generated-nonce buffer. |

- [`crypto\crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27227)

  **Call shape [`crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27227):**

  ```lm2
  crypto\monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2915)

  Source: [monocypher.h:105](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_65d0083669bd7a23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_djb](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L105)

- [`crypto\crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27240)

  **Call shape [`crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27240):**

  ```lm2
  crypto\monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2923)

  Source: [monocypher.h:107](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9d25129663d315e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_ietf](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L107)

- [`crypto\crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L27214)

  **Call shape [`crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L27214):**

  ```lm2
  crypto\monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2907)

  Source: [monocypher.h:103](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9651e5e3be7c7a79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_init_x](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L103)

- [`crypto\crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L27650)

  **Call shape [`crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L27650):**

  ```lm2
  crypto\monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2963)

  Source: [monocypher.h:82](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_227491c20a823ef3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_lock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L82)

- [`crypto\crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L27262)

  **Call shape [`crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L27262):**

  ```lm2
  crypto\monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2944)

  Source: [monocypher.h:115](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_0316a740b1025af2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_read](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L115)

- [`crypto\crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L27452)

  **Call shape [`crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L27452):**

  ```lm2
  crypto\monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2974)

  Source: [monocypher.h:88](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_7adfb907ea5532f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_unlock](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L88)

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
          []uint8_t: header [1 0 2 0]
          []uint8_t: message [108 97 117 110 99 104 32 97 116 32 100 97 119 110]
          [14]uint8_t: ciphertext
          [14]uint8_t: restored
          [16]uint8_t: tag
          size_t: i 0
          while: i < 32
              key[i] := i
              i += 1
          i := 0
          while: i < 24
              nonce[i] := 80 + i
              i += 1
          crypto\crypto_aead_lock(@ciphertext[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @message[0] 14)
          int: ok crypto\crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3&lang=en&ref=main#line-1)

- [`crypto\crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L27283)

  **Call shape [`crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L27283):**

  ```lm2
  crypto\monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2931)

  Source: [monocypher.h:110](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8a83be9eb1a02676).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_aead_write](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L110)

- [`crypto\crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L5031)

  **Call shape [`crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L5031):**

  ```lm2
  crypto\libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-48)

  Source: [crypto_secretbox.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L79) · [crypto_secretbox.c:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f10e1bec0a0c406).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371)

  **Call shape [`crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371):**

  ```lm2
  crypto\libsodium\crypto_secretbox_boxzerobytes()
  ```

  **C implementation:** [crypto_secretbox.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-24)

  Source: [crypto_secretbox.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1c42a2e6bfe928e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5536)

  **Call shape [`crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5536):**

  ```lm2
  crypto\libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-17)

  Source: [crypto_secretbox.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L48) · [crypto_secretbox_easy.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f76ba4d2ebabf72a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5040)

  **Call shape [`crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5040):**

  ```lm2
  crypto\libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-71)

  Source: [crypto_secretbox.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L37) · [crypto_secretbox_easy.c:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec4583545c41e0fe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8376)

  **Call shape [`crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8376):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keybytes()
  ```

  **C implementation:** [crypto_secretbox.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-6)

  Source: [crypto_secretbox.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e3c943d64ee5de6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9667)

  **Call shape [`crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9667):**

  ```lm2
  crypto\libsodium\crypto_secretbox_keygen(input_k)
  ```

  **C implementation:** [crypto_secretbox.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-64)

  Source: [crypto_secretbox.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L65) · [crypto_secretbox.c:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e5f28845d38ea58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8381)

  **Call shape [`crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8381):**

  ```lm2
  crypto\libsodium\crypto_secretbox_macbytes()
  ```

  **C implementation:** [crypto_secretbox.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-30)

  Source: [crypto_secretbox.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_892145b3988c65f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8386)

  **Call shape [`crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8386):**

  ```lm2
  crypto\libsodium\crypto_secretbox_messagebytes_max()
  ```

  **C implementation:** [crypto_secretbox.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-36)

  Source: [crypto_secretbox.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_adf7766535931a6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8391)

  **Call shape [`crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8391):**

  ```lm2
  crypto\libsodium\crypto_secretbox_noncebytes()
  ```

  **C implementation:** [crypto_secretbox.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-12)

  Source: [crypto_secretbox.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a932b334201e64dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L5213)

  **Call shape [`crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L5213):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-56)

  Source: [crypto_secretbox.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L84) · [crypto_secretbox.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox.c#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1889b68b0fbca317).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4636)

  **Call shape [`crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4636):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-83)

  Source: [crypto_secretbox.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L56) · [crypto_secretbox_easy.c:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9f91ce49971552f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5223)

  **Call shape [`crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L5223):**

  ```lm2
  crypto\libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-138)

  Source: [crypto_secretbox.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L42) · [crypto_secretbox_easy.c:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_secretbox/crypto_secretbox_easy.c#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac9f204d57e340d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7069)

  **Call shape [`crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7069):**

  ```lm2
  crypto\libsodium\crypto_secretbox_primitive()
  ```

  **C implementation:** [crypto_secretbox.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-42)

  Source: [crypto_secretbox.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_443ecbd2bfb9e203).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8448)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L8448):**

  ```lm2
  crypto\libsodium\crypto_secretbox_zerobytes()
  ```

  **C implementation:** [crypto_secretbox.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-18)

  Source: [crypto_secretbox.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L68) · [crypto_secretbox.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretbox.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dee361a7066b698f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25272)

  Abort an AEAD operation.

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

      olen = p - out;
      print_buf("out", out, olen);

  exit:
      psa_aead_abort(&op);   // required on errors, harmless on success
      return status;
  }

  /*
   * AEAD demo: set up key/alg, print out info, encrypt messages.
   */
  static psa_status_t aead_demo(const char *info)
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L25272):**

  ```lm2
  crypto\mbedtls\psa_aead_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the
  operation structure itself. Once aborted, the operation object
  can be reused for another operation by calling
  psa_aead_encrypt_setup() or psa_aead_decrypt_setup() again.

  You may call this function any time after the operation object has
  been initialized as described in #psa_aead_operation_t.

  In particular, calling psa_aead_abort() after the operation has been
  terminated by a call to psa_aead_abort(), psa_aead_finish() or
  psa_aead_verify() is safe and has no effect.

  Abort an AEAD operation.

  </details>

  **C implementation:** [psa_crypto.c:5634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5634)

  Source: [psa_crypto.c:5633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5633) · [crypto.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2821)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5714df27aa61bc07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13571)

  Process an authenticated decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The ciphertext is not authentic.
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13571):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_ciphertext input_ciphertext_length input_plaintext input_plaintext_size input_plaintext_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alg, `ciphertext_length`) where
  key_type is the type of `key.`
  - #PSA_AEAD_DECRYPT_OUTPUT_MAX_SIZE(\p
  ciphertext_length) evaluates to the maximum
  plaintext size of any supported AEAD
  decryption.
  key is not compatible with `alg`, or the encrypted data length
  is not acceptable for `alg.`
  alg is not supported or is not an AEAD algorithm.
  plaintext_size is too small.
  #PSA_AEAD_DECRYPT_OUTPUT_SIZE(`key_type`, `alg`,
  ciphertext_length) or
  #PSA_AEAD_DECRYPT_OUTPUT_MAX_SIZE(`ciphertext_length`) can be used
  to determine the required buffer size.

  </details>

  **C implementation:** [psa_crypto.c:4997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4997)

  Source: [crypto.h:2136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2136) · [crypto.h:2202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1ed3d0bde58cbc46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21226)

  Set the key for a multipart authenticated decryption operation.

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
  The operation state is not valid (it must be inactive), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21226):**

  ```lm2
  crypto\mbedtls\psa_aead_decrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to decrypt a message with authentication
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_aead_operation_t, e.g.
  #PSA_AEAD_OPERATION_INIT.
  -# Call psa_aead_decrypt_setup() to specify the algorithm and key.
  -# If needed, call psa_aead_set_lengths() to specify the length of the
  inputs to the subsequent calls to psa_aead_update_ad() and
  psa_aead_update(). See the documentation of psa_aead_set_lengths()
  for details.
  -# Call psa_aead_set_nonce() with the nonce for the decryption.
  -# Call psa_aead_update_ad() zero, one or more times, passing a fragment
  of the non-encrypted additional authenticated data each time.
  -# Call psa_aead_update() zero, one or more times, passing a fragment
  of the ciphertext to decrypt each time.
  -# Call psa_aead_verify().

  If an error occurs at any step after a call to psa_aead_decrypt_setup(),
  the operation will need to be reset by a call to psa_aead_abort(). The
  application may call psa_aead_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_aead_decrypt_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A successful call to psa_aead_verify().
  - A call to psa_aead_abort().

  key is not compatible with `alg.`
  alg is not supported or is not an AEAD algorithm.

  Set the key for a multipart authenticated decryption operation.

  </details>

  **C implementation:** [psa_crypto.c:5195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5195)

  Source: [psa_crypto.c:5194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5194) · [crypto.h:2324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2324)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9a804508be282d55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13614)

  Process an authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L13614):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_plaintext input_plaintext_length input_ciphertext input_ciphertext_size input_ciphertext_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alg, `plaintext_length`) where
  key_type is the type of `key.`
  - #PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(\p
  plaintext_length) evaluates to the maximum
  ciphertext size of any supported AEAD
  encryption.
  key is not compatible with `alg`, or `plaintext_length`
  is not acceptable for `alg.`
  alg is not supported or is not an AEAD algorithm.
  ciphertext_size is too small.
  #PSA_AEAD_ENCRYPT_OUTPUT_SIZE(`key_type`, `alg`,
  plaintext_length) or
  #PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(`plaintext_length`) can be used to
  determine the required buffer size.

  </details>

  **C implementation:** [psa_crypto.c:4931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-4931)

  Source: [crypto.h:2060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2060) · [crypto.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ab6a32337b55d92d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21244)

  Set the key for a multipart authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  unsigned char out[PSA_AEAD_ENCRYPT_OUTPUT_MAX_SIZE(MSG_MAX_SIZE)];
  unsigned char *p = out, *end = out + sizeof(out);
  unsigned char tag[PSA_AEAD_TAG_MAX_SIZE];

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21244):**

  ```lm2
  crypto\mbedtls\psa_aead_encrypt_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to encrypt a message with authentication
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_aead_operation_t, e.g.
  #PSA_AEAD_OPERATION_INIT.
  -# Call psa_aead_encrypt_setup() to specify the algorithm and key.
  -# If needed, call psa_aead_set_lengths() to specify the length of the
  inputs to the subsequent calls to psa_aead_update_ad() and
  psa_aead_update(). See the documentation of psa_aead_set_lengths()
  for details.
  -# Call either psa_aead_generate_nonce() or psa_aead_set_nonce() to
  generate or set the nonce. You should use
  psa_aead_generate_nonce() unless the protocol you are implementing
  requires a specific nonce value.
  -# Call psa_aead_update_ad() zero, one or more times, passing a fragment
  of the non-encrypted additional authenticated data each time.
  -# Call psa_aead_update() zero, one or more times, passing a fragment
  of the message to encrypt each time.
  -# Call psa_aead_finish().

  If an error occurs at any step after a call to psa_aead_encrypt_setup(),
  the operation will need to be reset by a call to psa_aead_abort(). The
  application may call psa_aead_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_aead_encrypt_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A successful call to psa_aead_finish().
  - A call to psa_aead_abort().

  key is not compatible with `alg.`
  alg is not supported or is not an AEAD algorithm.

  Set the key for a multipart authenticated encryption operation.

  </details>

  **C implementation:** [psa_crypto.c:5187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5187)

  Source: [psa_crypto.c:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5186) · [crypto.h:2254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c4e9f06ddd23307).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21338)

  Finish encrypting a message in an AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `ciphertext` or `tag` buffer is too small.
  #PSA_AEAD_FINISH_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_FINISH_OUTPUT_MAX_SIZE can be used to determine the
  required `ciphertext` buffer size. #PSA_AEAD_TAG_LENGTH(`key_type`,
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total length of input to psa_aead_update() so far is
  less than the plaintext length that was previously
  specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active encryption
  operation with a nonce set), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  memcpy(p, tag, olen_tag);
  p += olen_tag;

  olen = p - out;
  print_buf("out", out, olen);
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L21338):**

  ```lm2
  crypto\mbedtls\psa_aead_finish(input_operation input_ciphertext input_ciphertext_size input_ciphertext_length input_tag input_tag_size input_tag_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The operation must have been set up with psa_aead_encrypt_setup().

  This function finishes the authentication of the additional data
  formed by concatenating the inputs passed to preceding calls to
  psa_aead_update_ad() with the plaintext formed by concatenating the
  inputs passed to preceding calls to psa_aead_update().

  This function has two output buffers:
  - `ciphertext` contains trailing ciphertext that was buffered from
  preceding calls to psa_aead_update().
  - `tag` contains the authentication tag.

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  alg) where `key_type` is the type of key
  and `alg` is the algorithm that were used to
  set up the operation.
  - #PSA_AEAD_FINISH_OUTPUT_MAX_SIZE evaluates to
  the maximum output size of any supported AEAD
  algorithm.
  key_type and `key_bits` are the type and
  bit-size of the key, and `alg` is the
  algorithm that were used in the call to
  psa_aead_encrypt_setup().
  - #PSA_AEAD_TAG_MAX_SIZE evaluates to the
  maximum tag size of any supported AEAD
  algorithm.
  key_bits, `alg`) or #PSA_AEAD_TAG_MAX_SIZE can be used to
  determine the required `tag` buffer size.

  Finish encrypting a message in a multipart AEAD operation.

  </details>

  **C implementation:** [psa_crypto.c:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5538)

  Source: [psa_crypto.c:5537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5537) · [crypto.h:2652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a478072b569e31b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21267)

  Generate a random nonce for an authenticated encryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `nonce` buffer is too small.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active aead encrypt
  operation, with no nonce set), or the library has not been
  previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21267):**

  ```lm2
  crypto\mbedtls\psa_aead_generate_nonce(input_operation input_nonce input_nonce_size input_nonce_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a random nonce for the authenticated encryption
  operation with an appropriate size for the chosen algorithm, key type
  and key size.

  The application must call psa_aead_encrypt_setup() before
  calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  Generate a random nonce / IV for multipart AEAD operation

  </details>

  **C implementation:** [psa_crypto.c:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5238)

  Source: [psa_crypto.c:5237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5237) · [crypto.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85ead072fec7edea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23222)

  Return an initial value for an AEAD operation object.

  **Call shape [`psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L23222):**

  ```lm2
  crypto\mbedtls\psa_aead_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-192)

  Source: [crypto.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2250) · [crypto.h:2252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_88e4c4dc89cdedee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L21359)

  Declare the lengths of the message and additional data for AEAD.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  At least one of the lengths is not acceptable for the chosen
  algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and
  psa_aead_update_ad() and psa_aead_update() must not have been
  called yet), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L21359):**

  ```lm2
  crypto\mbedtls\psa_aead_set_lengths(input_operation input_ad_length input_plaintext_length)
  ```

  <a id="worked-capi_1f24662b2c8e3974"></a>
  **LMX example · `psa_aead_set_lengths`**

  Call `psa_aead_set_lengths` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed crypto\mbedtls\psa_aead_set_lengths(operation ad_length plaintext_length)
  int: matched observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  The application must call this function before calling
  psa_aead_update_ad() or psa_aead_update() if the algorithm for
  the operation requires it. If the algorithm does not require it,
  calling this function is optional, but if this function is called
  then the implementation must enforce the lengths.

  You may call this function before or after setting the nonce with
  psa_aead_set_nonce() or psa_aead_generate_nonce().

  - For #PSA_ALG_CCM, calling this function is required.
  - For #PSA_ALG_CHACHA20_POLY1305, the plaintext length must not
  exceed `UINT32_MAX * 64` bytes.
  - For the other AEAD algorithms defined in this specification, calling
  this function is not required.
  - For vendor-defined algorithm, refer to the vendor documentation.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  Declare the lengths of the message and additional data for multipart AEAD.

  </details>

  **C implementation:** [psa_crypto.c:5323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5323)

  Source: [psa_crypto.c:5322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5322) · [crypto.h:2469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2469)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1f24662b2c8e3974).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21167)

  Set the nonce for an authenticated encryption or decryption operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The size of `nonce` is not acceptable for the chosen algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, with no nonce
  set), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  unsigned char tag[PSA_AEAD_TAG_MAX_SIZE];

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L21167):**

  ```lm2
  crypto\mbedtls\psa_aead_set_nonce(input_operation input_nonce input_nonce_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the nonce for the authenticated
  encryption or decryption operation.

  The application must call psa_aead_encrypt_setup() or
  psa_aead_decrypt_setup() before calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  Set the nonce for a multipart authenticated encryption or decryption
  operation.

  note: When encrypting, applications should use psa_aead_generate_nonce()
  instead of this function, unless implementing a protocol that requires
  a non-random IV.

  </details>

  **C implementation:** [psa_crypto.c:5301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5301)

  Source: [psa_crypto.c:5299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5299) · [crypto.h:2430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c72fe519f0a209c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L21201)

  Encrypt or decrypt a message fragment in an active AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_AEAD_UPDATE_OUTPUT_SIZE(`key_type`, `alg`, `input_length`) or
  #PSA_AEAD_UPDATE_OUTPUT_MAX_SIZE(`input_length`) can be used to
  determine the required buffer size.
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total input length overflows the plaintext length that
  was previously specified with psa_aead_set_lengths(), or
  the total message length is not acceptable for the algorithm.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, have a nonce
  set, and have lengths set if required by the algorithm), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  memcpy(p, tag, olen_tag);
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L21201):**

  ```lm2
  crypto\mbedtls\psa_aead_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Before calling this function, you must:
  1. Call either psa_aead_encrypt_setup() or psa_aead_decrypt_setup().
  The choice of setup function determines whether this function
  encrypts or decrypts its input.
  2. Set the nonce with psa_aead_generate_nonce() or psa_aead_set_nonce().
  3. Call psa_aead_update_ad() to pass all the additional data.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  alg, `input_length`) where
  key_type is the type of key and `alg` is
  the algorithm that were used to set up the
  operation.
  - #PSA_AEAD_UPDATE_OUTPUT_MAX_SIZE(\p
  input_length) evaluates to the maximum
  output size of any supported AEAD
  algorithm.

  Encrypt or decrypt a message fragment in an active multipart AEAD
  operation.

  warning: When decrypting, until psa_aead_verify() has returned #PSA_SUCCESS,
  there is no guarantee that the input is valid. Therefore, until
  you have called psa_aead_verify() and it has returned #PSA_SUCCESS:
  - Do not use the output in any way other than storing it in a
  confidential location. If you take any action that depends
  on the tentative decrypted data, this action will need to be
  undone if the input turns out not to be valid. Furthermore,
  if an adversary can observe that this action took place
  (for example through timing), they may be able to use this
  fact as an oracle to decrypt any message encrypted with the
  same key.
  - In particular, do not copy the output anywhere but to a
  memory or storage space that you have exclusive access to.

  This function does not require the input to be aligned to any
  particular block boundary. If the implementation can only process
  a whole block at a time, it must consume all the input provided, but
  it may delay the end of the corresponding output until a subsequent
  call to psa_aead_update(), psa_aead_finish() or psa_aead_verify()
  provides sufficient input. The amount of data that can be delayed
  in this way is bounded by #PSA_AEAD_UPDATE_OUTPUT_SIZE.

  </details>

  **C implementation:** [psa_crypto.c:5451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5451)

  Source: [psa_crypto.c:5449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5449) · [crypto.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ffb3c0ccbbbd0dc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L21147)

  Pass additional data to an active AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The total input length overflows the additional data length that
  was previously specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, have a nonce
  set, have lengths set if required by the algorithm, and
  psa_aead_update() must not have been called yet), or the library
  has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c

  psa_aead_operation_t op = PSA_AEAD_OPERATION_INIT;
  PSA_CHECK(psa_aead_encrypt_setup(&op, key, alg));

  PSA_CHECK(psa_aead_set_nonce(&op, iv, iv_len));
  PSA_CHECK(psa_aead_update_ad(&op, ad, ad_len));
  PSA_CHECK(psa_aead_update(&op, part1, part1_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_update(&op, part2, part2_len, p, end - p, &olen));
  p += olen;
  PSA_CHECK(psa_aead_finish(&op, p, end - p, &olen,
                            tag, sizeof(tag), &olen_tag));
  p += olen;
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L21147):**

  ```lm2
  crypto\mbedtls\psa_aead_update_ad(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Additional data is authenticated, but not encrypted.

  You may call this function multiple times to pass successive fragments
  of the additional data. You may not call this function after passing
  data to encrypt or decrypt with psa_aead_update().

  Before calling this function, you must:
  1. Call either psa_aead_encrypt_setup() or psa_aead_decrypt_setup().
  2. Set the nonce with psa_aead_generate_nonce() or psa_aead_set_nonce().

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  Pass additional data to an active multipart AEAD operation.

  warning: When decrypting, until psa_aead_verify() has returned #PSA_SUCCESS,
  there is no guarantee that the input is valid. Therefore, until
  you have called psa_aead_verify() and it has returned #PSA_SUCCESS,
  treat the input as untrusted and prepare to undo any action that
  depends on the input if psa_aead_verify() returns an error status.

  </details>

  **C implementation:** [psa_crypto.c:5394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5394)

  Source: [psa_crypto.c:5393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5393) · [crypto.h:2516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2516)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eaee7d69ca8c9502).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L21302)

  Finish authenticating and decrypting a message in an AEAD operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_SIGNATURE
  The calculations were successful, but the authentication tag is
  not correct.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `plaintext` buffer is too small.
  #PSA_AEAD_VERIFY_OUTPUT_SIZE(`key_type`, `alg`) or
  #PSA_AEAD_VERIFY_OUTPUT_MAX_SIZE can be used to determine the
  required buffer size.
  #PSA_ERROR_INVALID_ARGUMENT
  The total length of input to psa_aead_update_ad() so far is
  less than the additional data length that was previously
  specified with psa_aead_set_lengths(), or
  the total length of input to psa_aead_update() so far is
  less than the plaintext length that was previously
  specified with psa_aead_set_lengths().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active decryption
  operation with a nonce set), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L21302):**

  ```lm2
  crypto\mbedtls\psa_aead_verify(input_operation input_plaintext input_plaintext_size input_plaintext_length input_tag input_tag_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The operation must have been set up with psa_aead_decrypt_setup().

  This function finishes the authenticated decryption of the message
  components:

  -  The additional data consisting of the concatenation of the inputs
  passed to preceding calls to psa_aead_update_ad().
  -  The ciphertext consisting of the concatenation of the inputs passed to
  preceding calls to psa_aead_update().
  -  The tag passed to this function call.

  If the authentication tag is correct, this function outputs any remaining
  plaintext and reports success. If the authentication tag is not correct,
  this function returns #PSA_ERROR_INVALID_SIGNATURE.

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_aead_abort().

  alg) where `key_type` is the type of key
  and `alg` is the algorithm that were used to
  set up the operation.
  - #PSA_AEAD_VERIFY_OUTPUT_MAX_SIZE evaluates to
  the maximum output size of any supported AEAD
  algorithm.

  Finish authenticating and decrypting a message in a multipart AEAD
  operation.

  note: Implementations shall make the best effort to ensure that the
  comparison between the actual tag and the expected tag is performed
  in constant time.

  </details>

  **C implementation:** [psa_crypto.c:5592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5592)

  Source: [psa_crypto.c:5590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L5590) · [crypto.h:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2739)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_42cd6bb114231ebc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Protected message streams

Stream state links successive messages; push and pull handle sending and receiving.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `k`, `header` | The key is 32 bytes. Init_push creates state and header[24]; the receiver passes that header to init_pull with the same key. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push reads a message and adds 17 bytes to ciphertext; pull recovers plaintext. Lengths are bytes, and *_p pointers receive written sizes. |
| `ad`, `adlen` | Additional data is authenticated for an individual message; pull receives the same bytes. |
| `tag`, `tag_p` | This is a message-type tag: MESSAGE, PUSH, REKEY or FINAL. Push takes tag and pull writes tag_p; the MAC is handled within ciphertext. |

- [`crypto\crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L8453)

  **Call shape [`crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L8453):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  <a id="worked-capi_129ebac4408885bd"></a>
  **LMX example · `crypto_secretstream_xchacha20poly1305_abytes`**

  How much space does a hexadecimal display of `crypto_secretstream_xchacha20poly1305_abytes()` bytes take?

  ```lm2
  size_t: bytes crypto\libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  size_t: hexDigits bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [secretstream_xchacha20poly1305.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-271)

  Source: [crypto_secretstream_xchacha20poly1305.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_129ebac4408885bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8458)

  **Call shape [`crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8458):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-277)

  Source: [crypto_secretstream_xchacha20poly1305.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2626b7d5dec43b92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3808)

  **Call shape [`crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3808):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-68)

  Source: [crypto_secretstream_xchacha20poly1305.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_53d0f60891f050ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3870)

  **Call shape [`crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3870):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-43)

  Source: [crypto_secretstream_xchacha20poly1305.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b64db7543d27a40d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8463)

  **Call shape [`crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8463):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-283)

  Source: [crypto_secretstream_xchacha20poly1305.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_94231f0d2a95bb91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9716)

  **Call shape [`crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9716):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-36)

  Source: [crypto_secretstream_xchacha20poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e7e41a104bdb9b2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8468)

  **Call shape [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8468):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-289)

  Source: [crypto_secretstream_xchacha20poly1305.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a015ac5d27bc007).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3832)

  **Call shape [`crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3832):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-180)

  Source: [crypto_secretstream_xchacha20poly1305.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_152e09fea7aeacef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3856)

  **Call shape [`crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3856):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-111)

  Source: [crypto_secretstream_xchacha20poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b24ee97ff44b32cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8888)

  **Call shape [`crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8888):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-83)

  Source: [crypto_secretstream_xchacha20poly1305.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ca372a9e9888eb6f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8473)

  **Call shape [`crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8473):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-265)

  Source: [crypto_secretstream_xchacha20poly1305.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9803c6142137e14e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8750)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8750):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-313)

  Source: [crypto_secretstream_xchacha20poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9df39aa25ba84d7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8755)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8755):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-295)

  Source: [crypto_secretstream_xchacha20poly1305.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_922c8d4c5faac1d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8760)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8760):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-301)

  Source: [crypto_secretstream_xchacha20poly1305.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8c73247af09ee71).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8765)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8765):**

  ```lm2
  crypto\libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-307)

  Source: [crypto_secretstream_xchacha20poly1305.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_secretstream_xchacha20poly1305.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac611aa1cc7f12b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: ChaCha20-Poly1305](https://en.wikipedia.org/wiki/ChaCha20-Poly1305) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
