# Authenticated encryption

Authenticated encryption — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

AEAD encrypts a message and authenticates it. Additional data is authenticated while remaining visible. Detached variants keep the tag separate from the ciphertext; the corresponding combined variants store it with the encrypted message.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2128) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9883) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25604) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto.crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6438)

  **LMX example:**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_abytes()
  ```

  Expected result — `32`.

  **Call shape [`crypto_aead_aegis128l_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6438):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_abytes()
  ```

  **C implementation:** [aead_aegis128l.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-43)

  Source: [crypto_aead_aegis128l.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4ef88f9e4de8749e).

  <a id="reading-method-capi_4ef88f9e4de8749e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5385)

  **Call shape [`crypto_aead_aegis128l_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5385):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-84)

  Source: [crypto_aead_aegis128l.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_aegis128l.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb2f9da6d4c0f428).

  <a id="reading-method-capi_bb2f9da6d4c0f428"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4872)

  **Call shape [`crypto_aead_aegis128l_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4872):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-128)

  Source: [crypto_aead_aegis128l.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_aegis128l.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_234561cac11a3d0a).

  <a id="reading-method-capi_234561cac11a3d0a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5130)

  **Call shape [`crypto_aead_aegis128l_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5130):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-61)

  Source: [crypto_aead_aegis128l.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-37) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_aegis128l.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6aaebc68b25450fb).

  <a id="reading-method-capi_6aaebc68b25450fb"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4982)

  **Call shape [`crypto_aead_aegis128l_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4982):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-107)

  Source: [crypto_aead_aegis128l.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_aegis128l.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7255e8edc44b6748).

  <a id="reading-method-capi_7255e8edc44b6748"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6443)

  **Call shape [`crypto_aead_aegis128l_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6443):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_keybytes()
  ```

  <a id="worked-capi_2154608646f83f89"></a>
  **LMX example · `crypto_aead_aegis128l_keybytes`**

  How much space does a hexadecimal display of `crypto_aead_aegis128l_keybytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_aegis128l_keybytes(), hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_aegis128l.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-25)

  Source: [crypto_aead_aegis128l.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2154608646f83f89).

  <a id="reading-method-capi_2154608646f83f89"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8373)

  **Call shape [`crypto_aead_aegis128l_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8373):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_keygen(input_k)
  ```

  **C implementation:** [aead_aegis128l.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-55)

  Source: [crypto_aead_aegis128l.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-85) · [LMX adapter: crypto.lm2:8368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8368) · [aead_aegis128l.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de6a1d52380ed173).

  <a id="reading-method-capi_de6a1d52380ed173"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6448)

  **Call shape [`crypto_aead_aegis128l_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6448):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_messagebytes_max()
  ```

  **C implementation:** [aead_aegis128l.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-49)

  Source: [crypto_aead_aegis128l.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fef71fa88ace208b).

  <a id="reading-method-capi_fef71fa88ace208b"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6453)

  **Call shape [`crypto_aead_aegis128l_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6453):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_npubbytes()
  ```

  **C implementation:** [aead_aegis128l.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-37)

  Source: [crypto_aead_aegis128l.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54ea105d344882e2).

  <a id="reading-method-capi_54ea105d344882e2"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6458)

  **Call shape [`crypto_aead_aegis128l_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6458):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis128l_nsecbytes()
  ```

  **C implementation:** [aead_aegis128l.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis128l%2Faead_aegis128l.c&lang=en#line-31)

  Source: [crypto_aead_aegis128l.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis128l.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c107613b09acc96d).

  <a id="reading-method-capi_c107613b09acc96d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

<a id="example-capi_4ef88f9e4de8749e"></a>
#### LMX example · `crypto_aead_aegis128l_abytes`

A record holds 100 data bytes and an AEGIS-128L authentication tag. Ask the library how many bytes the tag occupies.

```lm2
TaggedSize:
    return: size_t
    run:
        tagLength :size_t crypto.libsodium\crypto_aead_aegis128l_abytes()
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

- [`crypto.crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6463)

  **Call shape [`crypto_aead_aegis256_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6463):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_abytes()
  ```

  <a id="worked-capi_dc13ee77f628a020"></a>
  **LMX example · `crypto_aead_aegis256_abytes`**

  How much space does a hexadecimal display of `crypto_aead_aegis256_abytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_aegis256_abytes(), hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_aegis256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-43)

  Source: [crypto_aead_aegis256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dc13ee77f628a020).

  <a id="reading-method-capi_dc13ee77f628a020"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5400)

  **Call shape [`crypto_aead_aegis256_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5400):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-84)

  Source: [crypto_aead_aegis256.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_aegis256.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_814b28e26d3a9c7d).

  <a id="reading-method-capi_814b28e26d3a9c7d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4888)

  **Call shape [`crypto_aead_aegis256_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4888):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-128)

  Source: [crypto_aead_aegis256.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_aegis256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_117aacd77d669751).

  <a id="reading-method-capi_117aacd77d669751"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5146)

  **Call shape [`crypto_aead_aegis256_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5146):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-61)

  Source: [crypto_aead_aegis256.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-37) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_aegis256.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_08e00cdf68ae9da6).

  <a id="reading-method-capi_08e00cdf68ae9da6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5001)

  **Call shape [`crypto_aead_aegis256_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5001):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-107)

  Source: [crypto_aead_aegis256.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_aegis256.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_020973d48fb59b38).

  <a id="reading-method-capi_020973d48fb59b38"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6468)

  **Call shape [`crypto_aead_aegis256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6468):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_keybytes()
  ```

  **C implementation:** [aead_aegis256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-25)

  Source: [crypto_aead_aegis256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c0408165a18996b).

  <a id="reading-method-capi_1c0408165a18996b"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8383)

  **Call shape [`crypto_aead_aegis256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8383):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_keygen(input_k)
  ```

  **C implementation:** [aead_aegis256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-55)

  Source: [crypto_aead_aegis256.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-85) · [LMX adapter: crypto.lm2:8378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8378) · [aead_aegis256.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_729726f8cfa5fa76).

  <a id="reading-method-capi_729726f8cfa5fa76"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6473)

  **Call shape [`crypto_aead_aegis256_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6473):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_messagebytes_max()
  ```

  **C implementation:** [aead_aegis256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-49)

  Source: [crypto_aead_aegis256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_50180cee47645ce1).

  <a id="reading-method-capi_50180cee47645ce1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6478)

  **Call shape [`crypto_aead_aegis256_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6478):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_npubbytes()
  ```

  **C implementation:** [aead_aegis256.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-37)

  Source: [crypto_aead_aegis256.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_51feb6f7f1474102).

  <a id="reading-method-capi_51feb6f7f1474102"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6483)

  **Call shape [`crypto_aead_aegis256_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6483):**

  ```lm2
  crypto.libsodium\crypto_aead_aegis256_nsecbytes()
  ```

  **C implementation:** [aead_aegis256.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faegis256%2Faead_aegis256.c&lang=en#line-31)

  Source: [crypto_aead_aegis256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aegis256.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9941f525f490b834).

  <a id="reading-method-capi_9941f525f490b834"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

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

- [`crypto.crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6488)

  **Call shape [`crypto_aead_aes256gcm_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6488):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_abytes()
  ```

  **C implementation:** [aead_aes256gcm.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-27)

  Source: [crypto_aead_aes256gcm.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-51) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_44903bc0a496862b).

  <a id="reading-method-capi_44903bc0a496862b"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L2600)

  -- Precomputation interface --

  **Call shape [`crypto_aead_aes256gcm_beforenm`](../../docs/core_catalog/bindings/crypto.lm2#L2600):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_beforenm(input_ctx_ input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-100) · [aead_aes256gcm_aesni.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-720) · [aead_aes256gcm_armcrypto.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-772)

  Source: [crypto_aead_aes256gcm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-115) · [LMX adapter: crypto.lm2:2592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2592) · [crypto_aead_aes256gcm.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-118) · [LMX adapter: crypto.lm2:2592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1a782b1d1592e1a).

  <a id="reading-method-capi_f1a782b1d1592e1a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5415)

  **Call shape [`crypto_aead_aes256gcm_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5415):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-90) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-989) · [aead_aes256gcm_armcrypto.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1041)

  Source: [crypto_aead_aes256gcm.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-79) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_aes256gcm_aesni.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-989)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_452a85bc83404297).

  <a id="reading-method-capi_452a85bc83404297"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5358)

  **Call shape [`crypto_aead_aes256gcm_decrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5358):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_afternm(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-141) · [aead_aes256gcm_aesni.c:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-943) · [aead_aes256gcm_armcrypto.c:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-995)

  Source: [crypto_aead_aes256gcm.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-135) · [LMX adapter: crypto.lm2:5337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55449e33353daba1).

  <a id="reading-method-capi_55449e33353daba1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4904)

  **Call shape [`crypto_aead_aes256gcm_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4904):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-79) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-966) · [aead_aes256gcm_armcrypto.c:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1018)

  Source: [crypto_aead_aes256gcm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-104) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_aes256gcm_aesni.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-966)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7e54e538c7886dba).

  <a id="reading-method-capi_7e54e538c7886dba"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4789)

  **Call shape [`crypto_aead_aes256gcm_decrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L4789):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_decrypt_detached_afternm(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-130) · [aead_aes256gcm_aesni.c:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-898) · [aead_aes256gcm_armcrypto.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-950)

  Source: [crypto_aead_aes256gcm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-160) · [LMX adapter: crypto.lm2:4770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4770)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_350e1a52217d7469).

  <a id="reading-method-capi_350e1a52217d7469"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5162)

  **Call shape [`crypto_aead_aes256gcm_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5162):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-69) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-779) · [aead_aes256gcm_armcrypto.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-831)

  Source: [crypto_aead_aes256gcm.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-67) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_aes256gcm_aesni.c:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d467006fe7aaf24).

  <a id="reading-method-capi_9d467006fe7aaf24"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5235)

  **Call shape [`crypto_aead_aes256gcm_encrypt_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5235):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_afternm(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-119) · [aead_aes256gcm_aesni.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-819) · [aead_aes256gcm_armcrypto.c:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-871)

  Source: [crypto_aead_aes256gcm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-123) · [LMX adapter: crypto.lm2:5215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2750d89a355efd84).

  <a id="reading-method-capi_2750d89a355efd84"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5020)

  **Call shape [`crypto_aead_aes256gcm_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5020):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-58) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-797) · [aead_aes256gcm_armcrypto.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-849)

  Source: [crypto_aead_aes256gcm.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-91) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_aes256gcm_aesni.c:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b464d8ca7acf549c).

  <a id="reading-method-capi_b464d8ca7acf549c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5103)

  **Call shape [`crypto_aead_aes256gcm_encrypt_detached_afternm`](../../docs/core_catalog/bindings/crypto.lm2#L5103):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_encrypt_detached_afternm(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_ctx_)
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-107) · [aead_aes256gcm_aesni.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-737) · [aead_aes256gcm_armcrypto.c:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-789)

  Source: [crypto_aead_aes256gcm.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-147) · [LMX adapter: crypto.lm2:5082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5082)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_34de0f0bf802107f).

  <a id="reading-method-capi_34de0f0bf802107f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6400)

  **Call shape [`crypto_aead_aes256gcm_is_available`](../../docs/core_catalog/bindings/crypto.lm2#L6400):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_is_available()
  ```

  **C implementation — source variants:** [aead_aes256gcm.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-152) · [aead_aes256gcm_aesni.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faesni%2Faead_aes256gcm_aesni.c&lang=en#line-1011) · [aead_aes256gcm_armcrypto.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Farmcrypto%2Faead_aes256gcm_armcrypto.c&lang=en#line-1063)

  Source: [crypto_aead_aes256gcm.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-35) · [LMX adapter: crypto.lm2:6395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d1efa0bec8bfba28).

  <a id="reading-method-capi_d1efa0bec8bfba28"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6493)

  **Call shape [`crypto_aead_aes256gcm_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6493):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_keybytes()
  ```

  **C implementation:** [aead_aes256gcm.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-9)

  Source: [crypto_aead_aes256gcm.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-39) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5337de51a218b22).

  <a id="reading-method-capi_a5337de51a218b22"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8393)

  **Call shape [`crypto_aead_aes256gcm_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8393):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_keygen(input_k)
  ```

  **C implementation:** [aead_aes256gcm.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-45)

  Source: [crypto_aead_aes256gcm.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-172) · [LMX adapter: crypto.lm2:8388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8388) · [aead_aes256gcm.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5add172d04cf8753).

  <a id="reading-method-capi_5add172d04cf8753"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6498)

  **Call shape [`crypto_aead_aes256gcm_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6498):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_messagebytes_max()
  ```

  **C implementation:** [aead_aes256gcm.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-39)

  Source: [crypto_aead_aes256gcm.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-57) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_12161dbaef549de4).

  <a id="reading-method-capi_12161dbaef549de4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6503)

  **Call shape [`crypto_aead_aes256gcm_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6503):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_npubbytes()
  ```

  **C implementation:** [aead_aes256gcm.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-21)

  Source: [crypto_aead_aes256gcm.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-47) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b00bbf2c9a875b7).

  <a id="reading-method-capi_0b00bbf2c9a875b7"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6508)

  **Call shape [`crypto_aead_aes256gcm_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6508):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_nsecbytes()
  ```

  **C implementation:** [aead_aes256gcm.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-15)

  Source: [crypto_aead_aes256gcm.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-43) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e5cf7986cad45b5).

  <a id="reading-method-capi_4e5cf7986cad45b5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6513)

  **Call shape [`crypto_aead_aes256gcm_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6513):**

  ```lm2
  crypto.libsodium\crypto_aead_aes256gcm_statebytes()
  ```

  **C implementation:** [aead_aes256gcm.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Faes256gcm%2Faead_aes256gcm.c&lang=en#line-33)

  Source: [crypto_aead_aes256gcm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_aes256gcm.h&lang=en#line-64) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f87534e6d17b012).

  <a id="reading-method-capi_7f87534e6d17b012"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14238)

  This function performs a CCM authenticated decryption of a buffer.

  **Result:** `0` on success. This indicates that the message is authentic.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape [`mbedtls_ccm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14238):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
  ```

  **C implementation:** [ccm.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-633)

  Source: [ccm.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-228) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14205) · [ccm.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-259) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c379d272b1dbe832).

  <a id="reading-method-capi_c379d272b1dbe832"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14298)

  This function encrypts a buffer using CCM.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14298):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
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

  Source: [ccm.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-137) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14267) · [ccm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-173) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5daeae7aa31bec4a).

  <a id="reading-method-capi_5daeae7aa31bec4a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14200)

  This function finishes the CCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14200):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_finish(input_ctx input_tag input_tag_len)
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

  Source: [ccm.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-478) · [LMX adapter: crypto.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14186) · [ccm.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-509) · [LMX adapter: crypto.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_856a34175481d6ea).

  <a id="reading-method-capi_856a34175481d6ea"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21812)

  This function releases and clears the specified CCM context and underlying cipher sub-context.

  **Call shape [`mbedtls_ccm_free`](../../docs/core_catalog/bindings/crypto.lm2#L21812):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [ccm.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-100)

  Source: [ccm.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-97) · [ccm.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-128) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_826438a1c0b8076c).

  <a id="reading-method-capi_826438a1c0b8076c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21819)

  This function initializes the specified CCM context, to make references valid, and prepare the context for mbedtls_ccm_setkey() or mbedtls_ccm_free().

  **Call shape [`mbedtls_ccm_init`](../../docs/core_catalog/bindings/crypto.lm2#L21819):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ccm.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-47)

  Source: [ccm.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-44) · [ccm.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-101) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4fe0f6b5c9a82b6).

  <a id="reading-method-capi_b4fe0f6b5c9a82b6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10070)

  The CCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ccm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10070):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_self_test(input_verbose)
  ```

  <a id="worked-capi_9f830c39cb741946"></a>
  **LMX example · `mbedtls_ccm_self_test`**

  Run the CCM self-test quietly.

  ```lm2
  int:
      verbose := 0
      status := crypto.mbedtls\mbedtls_ccm_self_test(verbose)
      passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [ccm.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-694)

  Source: [ccm.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-513) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042) · [ccm.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-519) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f830c39cb741946).

  <a id="reading-method-capi_9f830c39cb741946"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14340)

  This function declares the lengths of the message and additional data for a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L14340):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_set_lengths(input_ctx input_total_ad_len input_plaintext_len input_tag_len)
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

  Source: [ccm.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-344) · [LMX adapter: crypto.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14326) · [ccm.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-371) · [LMX adapter: crypto.lm2:14326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14326)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cfa8cb4694051493).

  <a id="reading-method-capi_cfa8cb4694051493"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14181)

  This function initializes the CCM context set in the ctx parameter and sets the encryption key.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14181):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **C implementation:** [ccm.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-52)

  Source: [ccm.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-110) · [LMX adapter: crypto.lm2:14168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14168) · [ccm.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-123) · [LMX adapter: crypto.lm2:14168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_71af5f67150fa318).

  <a id="reading-method-capi_71af5f67150fa318"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14262)

  This function performs a CCM* authenticated decryption of a buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_AUTH_FAILED if the tag does not match.
  A cipher-specific error code on calculation failure.

  **Call shape [`mbedtls_ccm_star_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14262):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_star_auth_decrypt(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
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

  Source: [ccm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-265) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14205) · [ccm.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-305) · [LMX adapter: crypto.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14205)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_851434f41b570862).

  <a id="reading-method-capi_851434f41b570862"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14321)

  This function encrypts a buffer using CCM*.

  **Result:** `0` on success.
  A CCM or cipher-specific error code on failure.

  **Call shape [`mbedtls_ccm_star_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14321):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_star_encrypt_and_tag(input_ctx input_length input_iv input_iv_len input_ad input_ad_len input_input input_output input_tag input_tag_len)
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

  Source: [ccm.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fccm.c&lang=en#line-559) · [ccm.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-179) · [LMX adapter: crypto.lm2:14267](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14267)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ecfd0bf9d5951bd4).

  <a id="reading-method-capi_ecfd0bf9d5951bd4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14163)

  This function starts a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14163):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_starts(input_ctx input_mode input_iv input_iv_len)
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

  Source: [ccm.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-311) · [LMX adapter: crypto.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14147) · [ccm.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-339) · [LMX adapter: crypto.lm2:14147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d05edd02ef10b834).

  <a id="reading-method-capi_d05edd02ef10b834"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14142)

  This function feeds an input buffer into an ongoing CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_update`](../../docs/core_catalog/bindings/crypto.lm2#L14142):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_update(input_ctx input_input input_input_len input_output input_output_size input_output_len)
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

  Source: [ccm.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-410) · [LMX adapter: crypto.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14120) · [ccm.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-473) · [LMX adapter: crypto.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14120)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7036f913bdf43220).

  <a id="reading-method-capi_7036f913bdf43220"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14115)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a CCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CCM_BAD_INPUT on failure:

  **Call shape [`mbedtls_ccm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L14115):**

  ```lm2
  crypto.mbedtls\mbedtls_ccm_update_ad(input_ctx input_ad input_ad_len)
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

  Source: [ccm.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-376) · [LMX adapter: crypto.lm2:14101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14101) · [ccm.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fccm.h&lang=en#line-406) · [LMX adapter: crypto.lm2:14101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b79ba3582d6c43b4).

  <a id="reading-method-capi_b79ba3582d6c43b4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16486)

  This function performs a GCM authenticated decryption of a buffer.

  **Result:** `0` if successful and authenticated.
  #MBEDTLS_ERR_GCM_AUTH_FAILED if the tag does not match.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the decryption
  failed.

  **Call shape [`mbedtls_gcm_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L16486):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_auth_decrypt(input_ctx input_length input_iv input_iv_len input_add input_add_len input_tag input_tag_len input_input input_output)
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

  Source: [gcm.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-177) · [LMX adapter: crypto.lm2:16454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16454) · [gcm.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-212) · [LMX adapter: crypto.lm2:16454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4303ee9c141970c4).

  <a id="reading-method-capi_4303ee9c141970c4"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16401)

  This function performs GCM encryption or decryption of a buffer.

  **Result:** `0` if the encryption or decryption was performed
  successfully. Note that in #MBEDTLS_GCM_DECRYPT mode,
  this does not indicate that the data is authentic.
  #MBEDTLS_ERR_GCM_BAD_INPUT if the lengths or pointers are
  not valid or a cipher-specific error code if the encryption
  or decryption failed.

  **Call shape [`mbedtls_gcm_crypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16401):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_crypt_and_tag(input_ctx input_mode input_length input_iv input_iv_len input_add input_add_len input_input input_output input_tag_len input_tag)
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

  Source: [gcm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-115) · [LMX adapter: crypto.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16363) · [gcm.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-165) · [LMX adapter: crypto.lm2:16363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ed280348cacf334).

  <a id="reading-method-capi_6ed280348cacf334"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16449)

  This function finishes the GCM operation and generates the authentication tag.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  invalid value of `tag_len`,
  or `output_size` too small.

  **Call shape [`mbedtls_gcm_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16449):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_finish(input_ctx input_output input_output_size input_output_length input_tag input_tag_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It wraps up the GCM stream, and generates the
  tag. The tag can have a maximum length of 16 Bytes.

  </details>

  **C implementation:** [gcm.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-650)

  Source: [gcm.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-323) · [LMX adapter: crypto.lm2:16425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16425) · [gcm.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-356) · [LMX adapter: crypto.lm2:16425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cddac87033a31018).

  <a id="reading-method-capi_cddac87033a31018"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L22137)

  This function clears a GCM context and the underlying cipher sub-context.

  **Call shape [`mbedtls_gcm_free`](../../docs/core_catalog/bindings/crypto.lm2#L22137):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_free(input_ctx)
  ```

  **C implementation:** [gcm.c:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-770)

  Source: [gcm.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-361) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22131) · [gcm.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-368) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_47c86a9f37bfd538).

  <a id="reading-method-capi_47c86a9f37bfd538"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L22144)

  This function initializes the specified GCM context, to make references valid, and prepares the context for mbedtls_gcm_setkey() or mbedtls_gcm_free().

  **Call shape [`mbedtls_gcm_init`](../../docs/core_catalog/bindings/crypto.lm2#L22144):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function does not bind the GCM context to a particular
  cipher, nor set the key. For this purpose, use
  mbedtls_gcm_setkey().

  Initialize a context

  </details>

  **C implementation:** [gcm.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-53)

  Source: [gcm.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-50) · [gcm.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-81) · [LMX adapter: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_874d116791a59263).

  <a id="reading-method-capi_874d116791a59263"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10126)

  The GCM checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_gcm_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10126):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_self_test(input_verbose)
  ```

  **C implementation:** [gcm.c:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-1017)

  Source: [gcm.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-372) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042) · [gcm.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-378) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0ce30c2fc301d50).

  <a id="reading-method-capi_f0ce30c2fc301d50"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16420)

  This function associates a GCM context with a cipher algorithm and a key.

  **Result:** `0` on success.
  A cipher-specific error code on failure.

  **Call shape [`mbedtls_gcm_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L16420):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_setkey(input_ctx input_cipher input_key input_keybits)
  ```

  **C implementation:** [gcm.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-162)

  Source: [gcm.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-94) · [LMX adapter: crypto.lm2:16406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16406) · [gcm.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-110) · [LMX adapter: crypto.lm2:16406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16406)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93a2e4d9f1081363).

  <a id="reading-method-capi_93a2e4d9f1081363"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16358)

  This function starts a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_gcm_starts`](../../docs/core_catalog/bindings/crypto.lm2#L16358):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_starts(input_ctx input_mode input_iv input_iv_len)
  ```

  **C implementation:** [gcm.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-377)

  Source: [gcm.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-223) · [LMX adapter: crypto.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16344) · [gcm.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-236) · [LMX adapter: crypto.lm2:16344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f0a323bc9ba28e6).

  <a id="reading-method-capi_2f0a323bc9ba28e6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16339)

  This function feeds an input buffer into an ongoing GCM encryption or decryption operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_GCM_BAD_INPUT on failure:
  total input length too long,
  unsupported input/output buffer overlap detected,
  or `output_size` too small.

  **Call shape [`mbedtls_gcm_update`](../../docs/core_catalog/bindings/crypto.lm2#L16339):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_update(input_ctx input_input input_input_length input_output input_output_size input_output_length)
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

  Source: [gcm.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-265) · [LMX adapter: crypto.lm2:16317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16317) · [gcm.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-318) · [LMX adapter: crypto.lm2:16317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91f74ad023313bd7).

  <a id="reading-method-capi_91f74ad023313bd7"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16312)

  This function feeds an input buffer as associated data (authenticated but not encrypted data) in a GCM encryption or decryption operation.

  **Result:** `0` on success.

  **Call shape [`mbedtls_gcm_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16312):**

  ```lm2
  crypto.mbedtls\mbedtls_gcm_update_ad(input_ctx input_add input_add_len)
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

  Source: [gcm.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fgcm.c&lang=en#line-450) · [gcm.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fgcm.h&lang=en#line-241) · [LMX adapter: crypto.lm2:16299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b97311855f4c5ba).

  <a id="reading-method-capi_3b97311855f4c5ba"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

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

- [`crypto.crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6518)

  **Call shape [`crypto_aead_chacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6518):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_abytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-387)

  Source: [crypto_aead_chacha20poly1305.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-108) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec6b500cab4b0b8c).

  <a id="reading-method-capi_ec6b500cab4b0b8c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5430)

  **Call shape [`crypto_aead_chacha20poly1305_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5430):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-218)

  Source: [crypto_aead_chacha20poly1305.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-128) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_chacha20poly1305.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b7373d84e33805e).

  <a id="reading-method-capi_4b7373d84e33805e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4920)

  **Call shape [`crypto_aead_chacha20poly1305_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4920):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-167)

  Source: [crypto_aead_chacha20poly1305.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-153) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_chacha20poly1305.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00a8cb4abd18f3be).

  <a id="reading-method-capi_00a8cb4abd18f3be"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5178)

  **Call shape [`crypto_aead_chacha20poly1305_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5178):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-61)

  Source: [crypto_aead_chacha20poly1305.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-116) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_chacha20poly1305.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ceba091c0f8ab8aa).

  <a id="reading-method-capi_ceba091c0f8ab8aa"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5039)

  **Call shape [`crypto_aead_chacha20poly1305_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5039):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-21)

  Source: [crypto_aead_chacha20poly1305.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-140) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_chacha20poly1305.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ca1f5f2c43f85f2).

  <a id="reading-method-capi_7ca1f5f2c43f85f2"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6523)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6523):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_abytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-351)

  Source: [crypto_aead_chacha20poly1305.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e07036557a8bbd2).

  <a id="reading-method-capi_6e07036557a8bbd2"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5445)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5445):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-303)

  Source: [crypto_aead_chacha20poly1305.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-52) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_chacha20poly1305.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cd0e8b1931f5a43c).

  <a id="reading-method-capi_cd0e8b1931f5a43c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4936)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4936):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-248)

  Source: [crypto_aead_chacha20poly1305.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-77) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_chacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c57a7db260736bf5).

  <a id="reading-method-capi_c57a7db260736bf5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5194)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5194):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-136)

  Source: [crypto_aead_chacha20poly1305.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-40) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_chacha20poly1305.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cedb5d10010128c).

  <a id="reading-method-capi_0cedb5d10010128c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5058)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5058):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-92)

  Source: [crypto_aead_chacha20poly1305.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-64) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_chacha20poly1305.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3f177981f2947abb).

  <a id="reading-method-capi_3f177981f2947abb"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6529)

  -- IETF ChaCha20-Poly1305 construction with a 96-bit nonce and a 32-bit internal counter --

  **Call shape [`crypto_aead_chacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6529):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_keybytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-333)

  Source: [crypto_aead_chacha20poly1305.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-14) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433) · [crypto_aead_chacha20poly1305.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4760d4992a0c11b3).

  <a id="reading-method-capi_4760d4992a0c11b3"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8413)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8413):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_keygen(input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-363)

  Source: [crypto_aead_chacha20poly1305.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-89) · [LMX adapter: crypto.lm2:8408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8408) · [aead_chacha20poly1305.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-362)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ef5575b85e0ed58f).

  <a id="reading-method-capi_ef5575b85e0ed58f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6534)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6534):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_messagebytes_max()
  ```

  **C implementation:** [aead_chacha20poly1305.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-357)

  Source: [crypto_aead_chacha20poly1305.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-37) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0acf9f8bb81a184e).

  <a id="reading-method-capi_0acf9f8bb81a184e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6539)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6539):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_npubbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-339)

  Source: [crypto_aead_chacha20poly1305.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-27) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e5b66c71123bc8d6).

  <a id="reading-method-capi_e5b66c71123bc8d6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6544)

  **Call shape [`crypto_aead_chacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6544):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_ietf_nsecbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-345)

  Source: [crypto_aead_chacha20poly1305.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_52eb74c033f5628e).

  <a id="reading-method-capi_52eb74c033f5628e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6550)

  -- Original ChaCha20-Poly1305 construction with a 64-bit nonce and a 64-bit internal counter --

  **Call shape [`crypto_aead_chacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6550):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_keybytes()
  ```

  <a id="worked-capi_aba3d3ddede0c026"></a>
  **LMX example · `crypto_aead_chacha20poly1305_keybytes`**

  How much space does a hexadecimal display of `crypto_aead_chacha20poly1305_keybytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_aead_chacha20poly1305_keybytes()
      hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [aead_chacha20poly1305.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-369)

  Source: [crypto_aead_chacha20poly1305.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-92) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433) · [crypto_aead_chacha20poly1305.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-96) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_aba3d3ddede0c026).

  <a id="reading-method-capi_aba3d3ddede0c026"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8403)

  **Call shape [`crypto_aead_chacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8403):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_keygen(input_k)
  ```

  **C implementation:** [aead_chacha20poly1305.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-399)

  Source: [crypto_aead_chacha20poly1305.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-165) · [LMX adapter: crypto.lm2:8398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8398) · [aead_chacha20poly1305.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8c3d884aa974354e).

  <a id="reading-method-capi_8c3d884aa974354e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6555)

  **Call shape [`crypto_aead_chacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6555):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [aead_chacha20poly1305.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-393)

  Source: [crypto_aead_chacha20poly1305.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-113) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32a4e02e87c4643f).

  <a id="reading-method-capi_32a4e02e87c4643f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6560)

  **Call shape [`crypto_aead_chacha20poly1305_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6560):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_npubbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-375)

  Source: [crypto_aead_chacha20poly1305.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-104) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5ebb345bc12dc41d).

  <a id="reading-method-capi_5ebb345bc12dc41d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6565)

  **Call shape [`crypto_aead_chacha20poly1305_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6565):**

  ```lm2
  crypto.libsodium\crypto_aead_chacha20poly1305_nsecbytes()
  ```

  **C implementation:** [aead_chacha20poly1305.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fchacha20poly1305%2Faead_chacha20poly1305.c&lang=en#line-381)

  Source: [crypto_aead_chacha20poly1305.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_chacha20poly1305.h&lang=en#line-100) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5016d86443e6d096).

  <a id="reading-method-capi_5016d86443e6d096"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6570)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L6570):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_abytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-248)

  Source: [crypto_aead_xchacha20poly1305.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-28) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7806ee22f48ef193).

  <a id="reading-method-capi_7806ee22f48ef193"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5460)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5460):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt(input_m input_mlen_p input_nsec input_c input_clen input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-200)

  Source: [crypto_aead_xchacha20poly1305.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-48) · [LMX adapter: crypto.lm2:5363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5363) · [aead_xchacha20poly1305.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e1ebe79f80a49c2d).

  <a id="reading-method-capi_e1ebe79f80a49c2d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4952)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_decrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4952):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_decrypt_detached(input_m input_nsec input_c input_clen input_mac input_ad input_adlen input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-176)

  Source: [crypto_aead_xchacha20poly1305.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-73) · [LMX adapter: crypto.lm2:4851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4851) · [aead_xchacha20poly1305.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6696d433f10c6184).

  <a id="reading-method-capi_6696d433f10c6184"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5210)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L5210):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt(input_c input_clen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-148)

  Source: [crypto_aead_xchacha20poly1305.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-36) · [LMX adapter: crypto.lm2:5108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5108) · [aead_xchacha20poly1305.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_428380fd298fb245).

  <a id="reading-method-capi_428380fd298fb245"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5077)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_encrypt_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5077):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_encrypt_detached(input_c input_mac input_maclen_p input_m input_mlen input_ad input_adlen input_nsec input_npub input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-122)

  Source: [crypto_aead_xchacha20poly1305.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-60) · [LMX adapter: crypto.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4957) · [aead_xchacha20poly1305.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_43e86c805b324b8c).

  <a id="reading-method-capi_43e86c805b324b8c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6575)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6575):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_keybytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-230)

  Source: [crypto_aead_xchacha20poly1305.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-16) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_736ce6f9652cffca).

  <a id="reading-method-capi_736ce6f9652cffca"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8423)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8423):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_keygen(input_k)
  ```

  **C implementation:** [aead_xchacha20poly1305.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-260)

  Source: [crypto_aead_xchacha20poly1305.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-85) · [LMX adapter: crypto.lm2:8418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8418) · [aead_xchacha20poly1305.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-259)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_163470819bd10f6a).

  <a id="reading-method-capi_163470819bd10f6a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6580)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6580):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_messagebytes_max()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-254)

  Source: [crypto_aead_xchacha20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7476a5909975ffaf).

  <a id="reading-method-capi_7476a5909975ffaf"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6585)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_npubbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6585):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_npubbytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-236)

  Source: [crypto_aead_xchacha20poly1305.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c997018cc8004543).

  <a id="reading-method-capi_c997018cc8004543"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6590)

  **Call shape [`crypto_aead_xchacha20poly1305_ietf_nsecbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6590):**

  ```lm2
  crypto.libsodium\crypto_aead_xchacha20poly1305_ietf_nsecbytes()
  ```

  **C implementation:** [aead_xchacha20poly1305.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_aead%2Fxchacha20poly1305%2Faead_xchacha20poly1305.c&lang=en#line-242)

  Source: [crypto_aead_xchacha20poly1305.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_aead_xchacha20poly1305.h&lang=en#line-20) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9e9751b53d527f68).

  <a id="reading-method-capi_9e9751b53d527f68"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4846)

  **Call shape [`crypto_secretbox_xchacha20poly1305_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4846):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-19)

  Source: [crypto_secretbox_xchacha20poly1305.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-49) · [LMX adapter: crypto.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4794) · [secretbox_xchacha20poly1305.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_90adee2b03990c5b).

  <a id="reading-method-capi_90adee2b03990c5b"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4358)

  **Call shape [`crypto_secretbox_xchacha20poly1305_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4358):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_easy(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-75)

  Source: [crypto_secretbox_xchacha20poly1305.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-33) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4281) · [secretbox_xchacha20poly1305.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_acbaf4d945e6004a).

  <a id="reading-method-capi_acbaf4d945e6004a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7704)

  **Call shape [`crypto_secretbox_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7704):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_keybytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-159)

  Source: [crypto_secretbox_xchacha20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec2818a1186acc56).

  <a id="reading-method-capi_ec2818a1186acc56"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7709)

  **Call shape [`crypto_secretbox_xchacha20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7709):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_macbytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-171)

  Source: [crypto_secretbox_xchacha20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6f81f4e6582f5ed2).

  <a id="reading-method-capi_6f81f4e6582f5ed2"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7714)

  **Call shape [`crypto_secretbox_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7714):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-177)

  Source: [crypto_secretbox_xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_05d0d678723038d0).

  <a id="reading-method-capi_05d0d678723038d0"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7719)

  **Call shape [`crypto_secretbox_xchacha20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7719):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_noncebytes()
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-165)

  Source: [crypto_secretbox_xchacha20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2da6d858905c496d).

  <a id="reading-method-capi_2da6d858905c496d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3964)

  **Call shape [`crypto_secretbox_xchacha20poly1305_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3964):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-89)

  Source: [crypto_secretbox_xchacha20poly1305.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-58) · [LMX adapter: crypto.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3913) · [secretbox_xchacha20poly1305.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c378a6708ba4044e).

  <a id="reading-method-capi_c378a6708ba4044e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4541)

  **Call shape [`crypto_secretbox_xchacha20poly1305_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4541):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xchacha20poly1305_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-144)

  Source: [crypto_secretbox_xchacha20poly1305.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xchacha20poly1305.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4460) · [secretbox_xchacha20poly1305.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxchacha20poly1305%2Fsecretbox_xchacha20poly1305.c&lang=en#line-144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b91931ceab6b49a).

  <a id="reading-method-capi_6b91931ceab6b49a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4370)

  **Call shape [`crypto_secretbox_xsalsa20poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L4370):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-8)

  Source: [crypto_secretbox_xsalsa20poly1305.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-34) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4281) · [secretbox_xsalsa20poly1305.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-8)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_04f9902e451073bc).

  <a id="reading-method-capi_04f9902e451073bc"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7725)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_secretbox_xsalsa20poly1305_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7725):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_boxzerobytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-70)

  Source: [crypto_secretbox_xsalsa20poly1305.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-53) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433) · [crypto_secretbox_xsalsa20poly1305.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-57) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a00a65d01672793).

  <a id="reading-method-capi_2a00a65d01672793"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7730)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7730):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_keybytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-52)

  Source: [crypto_secretbox_xsalsa20poly1305.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30b06352fbb6d978).

  <a id="reading-method-capi_30b06352fbb6d978"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8586)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8586):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_keygen(input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-88)

  Source: [crypto_secretbox_xsalsa20poly1305.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-50) · [LMX adapter: crypto.lm2:8581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8581) · [secretbox_xsalsa20poly1305.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7d1155d5b06310e4).

  <a id="reading-method-capi_7d1155d5b06310e4"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7735)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7735):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_macbytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-76)

  Source: [crypto_secretbox_xsalsa20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6290ff64d5d84300).

  <a id="reading-method-capi_6290ff64d5d84300"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7740)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7740):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-82)

  Source: [crypto_secretbox_xsalsa20poly1305.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-31) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de64e3701bbda3a1).

  <a id="reading-method-capi_de64e3701bbda3a1"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7745)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7745):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_noncebytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-58)

  Source: [crypto_secretbox_xsalsa20poly1305.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ffb4bf0d877aebc).

  <a id="reading-method-capi_3ffb4bf0d877aebc"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4553)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_open`](../../docs/core_catalog/bindings/crypto.lm2#L4553):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_open(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-27)

  Source: [crypto_secretbox_xsalsa20poly1305.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-42) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4460) · [secretbox_xsalsa20poly1305.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-27)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df53f2eedb95e476).

  <a id="reading-method-capi_df53f2eedb95e476"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7750)

  **Call shape [`crypto_secretbox_xsalsa20poly1305_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7750):**

  ```lm2
  crypto.libsodium\crypto_secretbox_xsalsa20poly1305_zerobytes()
  ```

  **C implementation:** [secretbox_xsalsa20poly1305.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fxsalsa20poly1305%2Fsecretbox_xsalsa20poly1305.c&lang=en#line-64)

  Source: [crypto_secretbox_xsalsa20poly1305.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox_xsalsa20poly1305.h&lang=en#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21db877a58a73f53).

  <a id="reading-method-capi_21db877a58a73f53"></a>

  [Explore: How cryptographic hashes differ from message authentication codes](../read.html?doc=html/reading/hash-authentication.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14478)

  This function performs a complete ChaCha20-Poly1305 authenticated decryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_AUTH_FAILED
  if the data was not authentic.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_auth_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14478):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_auth_decrypt(input_ctx input_length input_nonce input_aad input_aad_len input_tag input_input input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_chachapoly_setkey().

  note: Before using this function, you must set the key with

  </details>

  **C implementation:** [chachapoly.c:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-300)

  Source: [chachapoly.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-300) · [LMX adapter: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14451) · [chachapoly.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-328) · [LMX adapter: crypto.lm2:14451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c1bb3fc667f9c8c7).

  <a id="reading-method-capi_c1bb3fc667f9c8c7"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14510)

  This function performs a complete ChaCha20-Poly1305 authenticated encryption with the previously-set key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `length` bytes would make the 32-bit block
  counter wrap.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_encrypt_and_tag`](../../docs/core_catalog/bindings/crypto.lm2#L14510):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_encrypt_and_tag(input_ctx input_length input_nonce input_aad input_aad_len input_input input_output input_tag)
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

  Source: [chachapoly.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-259) · [LMX adapter: crypto.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14483) · [chachapoly.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-291) · [LMX adapter: crypto.lm2:14483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14483)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bca474ceb7b98998).

  <a id="reading-method-capi_bca474ceb7b98998"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14547)

  This function finished the ChaCha20-Poly1305 operation and generates the MAC (authentication tag).

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_finish`](../../docs/core_catalog/bindings/crypto.lm2#L14547):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_finish(input_ctx input_mac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Decryption with the piecewise API is discouraged, see the
  warning on `mbedtls_chachapoly_init`().

  </details>

  **C implementation:** [chachapoly.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-213)

  Source: [chachapoly.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-240) · [LMX adapter: crypto.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14537) · [chachapoly.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-256) · [LMX adapter: crypto.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c33ca3b1bc59eabc).

  <a id="reading-method-capi_c33ca3b1bc59eabc"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21847)

  This function releases and clears the specified ChaCha20-Poly1305 context.

  **Call shape [`mbedtls_chachapoly_free`](../../docs/core_catalog/bindings/crypto.lm2#L21847):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_free(input_ctx)
  ```

  **C implementation:** [chachapoly.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-82)

  Source: [chachapoly.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-106) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21841) · [chachapoly.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-113) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e1d6ef8e16f58108).

  <a id="reading-method-capi_e1d6ef8e16f58108"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21853)

  This function initializes the specified ChaCha20-Poly1305 context.

  **Call shape [`mbedtls_chachapoly_init`](../../docs/core_catalog/bindings/crypto.lm2#L21853):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_init(input_ctx)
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

  Source: [chachapoly.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-62) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21841) · [chachapoly.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-104) · [LMX adapter: crypto.lm2:21841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21841)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0df41f23fb91b4ef).

  <a id="reading-method-capi_0df41f23fb91b4ef"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10084)

  The ChaCha20-Poly1305 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_chachapoly_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10084):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_self_test(input_verbose)
  ```

  **C implementation:** [chachapoly.c:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-436)

  Source: [chachapoly.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-338) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042) · [chachapoly.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-344) · [LMX adapter: crypto.lm2:10042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7fbceb1925cdd5a).

  <a id="reading-method-capi_f7fbceb1925cdd5a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14427)

  This function sets the ChaCha20-Poly1305 symmetric encryption key.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L14427):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_setkey(input_ctx input_key)
  ```

  **C implementation:** [chachapoly.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchachapoly.c&lang=en#line-96)

  Source: [chachapoly.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-115) · [LMX adapter: crypto.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14417) · [chachapoly.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-126) · [LMX adapter: crypto.lm2:14417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fc8ba7588a1e548d).

  <a id="reading-method-capi_fc8ba7588a1e548d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14412)

  This function starts a ChaCha20-Poly1305 encryption or decryption operation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_chachapoly_starts`](../../docs/core_catalog/bindings/crypto.lm2#L14412):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_starts(input_ctx input_nonce input_mode)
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

  Source: [chachapoly.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-129) · [LMX adapter: crypto.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14398) · [chachapoly.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-154) · [LMX adapter: crypto.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90086349242cccab).

  <a id="reading-method-capi_90086349242cccab"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14532)

  Thus function feeds data to be encrypted or decrypted into an on-going ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operation has not been started or has been
  finished.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA
  if processing `len` bytes would make the 32-bit block
  counter wrap.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_chachapoly_update`](../../docs/core_catalog/bindings/crypto.lm2#L14532):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_update(input_ctx input_len input_input input_output)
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

  Source: [chachapoly.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-201) · [LMX adapter: crypto.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14515) · [chachapoly.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-235) · [LMX adapter: crypto.lm2:14515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_62921816204578c9).

  <a id="reading-method-capi_62921816204578c9"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14446)

  This function feeds additional data to be authenticated into an ongoing ChaCha20-Poly1305 operation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_POLY1305_BAD_INPUT_DATA
  if `ctx` or `aad` are NULL.
  #MBEDTLS_ERR_CHACHAPOLY_BAD_STATE
  if the operations has not been started or has been
  finished, or if the AAD has been finished.

  **Call shape [`mbedtls_chachapoly_update_aad`](../../docs/core_catalog/bindings/crypto.lm2#L14446):**

  ```lm2
  crypto.mbedtls\mbedtls_chachapoly_update_aad(input_ctx input_aad input_aad_len)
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

  Source: [chachapoly.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-158) · [LMX adapter: crypto.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14432) · [chachapoly.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchachapoly.h&lang=en#line-197) · [LMX adapter: crypto.lm2:14432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14432)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ba54ff7fcc024c7a).

  <a id="reading-method-capi_ba54ff7fcc024c7a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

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

- [`crypto.crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L25720)

  **Call shape [`crypto_aead_init_djb`](../../docs/core_catalog/bindings/crypto.lm2#L25720):**

  ```lm2
  crypto.monocypher\crypto_aead_init_djb(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2915)

  Source: [monocypher.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-105) · [LMX adapter: crypto.lm2:25713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25713)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_65d0083669bd7a23).

  <a id="reading-method-capi_65d0083669bd7a23"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25732)

  **Call shape [`crypto_aead_init_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L25732):**

  ```lm2
  crypto.monocypher\crypto_aead_init_ietf(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2923)

  Source: [monocypher.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-107) · [LMX adapter: crypto.lm2:25725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25725)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9d25129663d315e5).

  <a id="reading-method-capi_9d25129663d315e5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L25708)

  **Call shape [`crypto_aead_init_x`](../../docs/core_catalog/bindings/crypto.lm2#L25708):**

  ```lm2
  crypto.monocypher\crypto_aead_init_x(input_ctx input_key input_nonce)
  ```

  **C implementation:** [monocypher.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2907)

  Source: [monocypher.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-103) · [LMX adapter: crypto.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25701)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9651e5e3be7c7a79).

  <a id="reading-method-capi_9651e5e3be7c7a79"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L26155)

  **Call shape [`crypto_aead_lock`](../../docs/core_catalog/bindings/crypto.lm2#L26155):**

  ```lm2
  crypto.monocypher\crypto_aead_lock(input_cipher_text input_mac input_key input_nonce input_ad input_ad_size input_plain_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2963)

  Source: [monocypher.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-82) · [LMX adapter: crypto.lm2:26137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26137)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_227491c20a823ef3).

  <a id="reading-method-capi_227491c20a823ef3"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L25755)

  **Call shape [`crypto_aead_read`](../../docs/core_catalog/bindings/crypto.lm2#L25755):**

  ```lm2
  crypto.monocypher\crypto_aead_read(input_ctx input_plain_text input_mac input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2944)

  Source: [monocypher.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-115) · [LMX adapter: crypto.lm2:25737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25737)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_0316a740b1025af2).

  <a id="reading-method-capi_0316a740b1025af2"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L25958)

  **Call shape [`crypto_aead_unlock`](../../docs/core_catalog/bindings/crypto.lm2#L25958):**

  ```lm2
  crypto.monocypher\crypto_aead_unlock(input_plain_text input_mac input_key input_nonce input_ad input_ad_size input_cipher_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2974)

  Source: [monocypher.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-88) · [LMX adapter: crypto.lm2:25940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25940)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_7adfb907ea5532f1).

  <a id="reading-method-capi_7adfb907ea5532f1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

  <a id="scenario-monocypher-authenticated-message"></a>
  **Authenticate ciphertext and its cleartext header**

  Encrypt “launch at dawn” while authenticating a four-byte cleartext header. The key and nonce are fixed inputs for this reproducible example.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherAuthenticatedMessage:
      return: int
      run:
          key :[32]uint8_t
          nonce :[24]uint8_t
          []uint8_t:
              header := [1 0 2 0]
              message := [108 97 117 110 99 104 32 97 116 32 100 97 119 110]
          [14]uint8_t: ciphertext restored
          tag :[16]uint8_t
          i :size_t 0
          while: i < 32
              key[i] := i
              i += 1
          i := 0
          while: i < 24
              nonce[i] := 80 + i
              i += 1
          crypto.crypto_aead_lock(@ciphertext[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @message[0] 14)
          ok :int (crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0)
          if: ok != 0
              ok := standard.memcmp(@restored[0] @message[0] 14) = 0
          ciphertext[0] ^= 1
          if: crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
              ok := 0
          ciphertext[0] ^= 1
          header[0] ^= 1
          if: crypto.crypto_aead_unlock(@restored[0] @tag[0] @key[0] @nonce[0] @header[0] 4 @ciphertext[0] 14) = 0
              ok := 0
          crypto.crypto_wipe(@key[0] 32)
          crypto.crypto_wipe(@restored[0] 14)
          if: ok = 0
              return: 1
          standard.puts("monocypher-authenticated-message: ok")
          return: 0
  ```

  The original message authenticates and is recovered. Changing one byte of either the ciphertext or header causes authentication to fail.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-authenticated-message.lm3&lang=en&ref=main#line-1)

- [`crypto.crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L25777)

  **Call shape [`crypto_aead_write`](../../docs/core_catalog/bindings/crypto.lm2#L25777):**

  ```lm2
  crypto.monocypher\crypto_aead_write(input_ctx input_cipher_text input_mac input_ad input_ad_size input_plain_text input_text_size)
  ```

  **C implementation:** [monocypher.c:2931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2931)

  Source: [monocypher.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-110) · [LMX adapter: crypto.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25760)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8a83be9eb1a02676).

  <a id="reading-method-capi_8a83be9eb1a02676"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L4338)

  **Call shape [`crypto_secretbox`](../../docs/core_catalog/bindings/crypto.lm2#L4338):**

  ```lm2
  crypto.libsodium\crypto_secretbox(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-48)

  Source: [crypto_secretbox.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-79) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4281) · [crypto_secretbox.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f10e1bec0a0c406).

  <a id="reading-method-capi_7f10e1bec0a0c406"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7679)

  **Call shape [`crypto_secretbox_boxzerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7679):**

  ```lm2
  crypto.libsodium\crypto_secretbox_boxzerobytes()
  ```

  **C implementation:** [crypto_secretbox.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-24)

  Source: [crypto_secretbox.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-76) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1c42a2e6bfe928e).

  <a id="reading-method-capi_f1c42a2e6bfe928e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4833)

  **Call shape [`crypto_secretbox_detached`](../../docs/core_catalog/bindings/crypto.lm2#L4833):**

  ```lm2
  crypto.libsodium\crypto_secretbox_detached(input_c input_mac input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-17)

  Source: [crypto_secretbox.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-48) · [LMX adapter: crypto.lm2:4794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4794) · [crypto_secretbox_easy.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f76ba4d2ebabf72a).

  <a id="reading-method-capi_f76ba4d2ebabf72a"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4347)

  **Call shape [`crypto_secretbox_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4347):**

  ```lm2
  crypto.libsodium\crypto_secretbox_easy(input_c input_m input_mlen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-71)

  Source: [crypto_secretbox.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-37) · [LMX adapter: crypto.lm2:4281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4281) · [crypto_secretbox_easy.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec4583545c41e0fe).

  <a id="reading-method-capi_ec4583545c41e0fe"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7684)

  **Call shape [`crypto_secretbox_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7684):**

  ```lm2
  crypto.libsodium\crypto_secretbox_keybytes()
  ```

  **C implementation:** [crypto_secretbox.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-6)

  Source: [crypto_secretbox.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e3c943d64ee5de6).

  <a id="reading-method-capi_4e3c943d64ee5de6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8576)

  **Call shape [`crypto_secretbox_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8576):**

  ```lm2
  crypto.libsodium\crypto_secretbox_keygen(input_k)
  ```

  **C implementation:** [crypto_secretbox.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-64)

  Source: [crypto_secretbox.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-65) · [LMX adapter: crypto.lm2:8571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8571) · [crypto_secretbox.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e5f28845d38ea58).

  <a id="reading-method-capi_0e5f28845d38ea58"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7689)

  **Call shape [`crypto_secretbox_macbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7689):**

  ```lm2
  crypto.libsodium\crypto_secretbox_macbytes()
  ```

  **C implementation:** [crypto_secretbox.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-30)

  Source: [crypto_secretbox.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_892145b3988c65f1).

  <a id="reading-method-capi_892145b3988c65f1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7694)

  **Call shape [`crypto_secretbox_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7694):**

  ```lm2
  crypto.libsodium\crypto_secretbox_messagebytes_max()
  ```

  **C implementation:** [crypto_secretbox.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-36)

  Source: [crypto_secretbox.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_adf7766535931a6c).

  <a id="reading-method-capi_adf7766535931a6c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7699)

  **Call shape [`crypto_secretbox_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7699):**

  ```lm2
  crypto.libsodium\crypto_secretbox_noncebytes()
  ```

  **C implementation:** [crypto_secretbox.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-12)

  Source: [crypto_secretbox.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a932b334201e64dd).

  <a id="reading-method-capi_a932b334201e64dd"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L4519)

  **Call shape [`crypto_secretbox_open`](../../docs/core_catalog/bindings/crypto.lm2#L4519):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-56)

  Source: [crypto_secretbox.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-84) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4460) · [crypto_secretbox.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1889b68b0fbca317).

  <a id="reading-method-capi_1889b68b0fbca317"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3951)

  **Call shape [`crypto_secretbox_open_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3951):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open_detached(input_m input_c input_mac input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-83)

  Source: [crypto_secretbox.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-56) · [LMX adapter: crypto.lm2:3913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3913) · [crypto_secretbox_easy.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9f91ce49971552f1).

  <a id="reading-method-capi_9f91ce49971552f1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4529)

  **Call shape [`crypto_secretbox_open_easy`](../../docs/core_catalog/bindings/crypto.lm2#L4529):**

  ```lm2
  crypto.libsodium\crypto_secretbox_open_easy(input_m input_c input_clen input_n input_k)
  ```

  **C implementation:** [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-138)

  Source: [crypto_secretbox.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-42) · [LMX adapter: crypto.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4460) · [crypto_secretbox_easy.c:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox_easy.c&lang=en#line-138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac9f204d57e340d5).

  <a id="reading-method-capi_ac9f204d57e340d5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6377)

  **Call shape [`crypto_secretbox_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6377):**

  ```lm2
  crypto.libsodium\crypto_secretbox_primitive()
  ```

  **C implementation:** [crypto_secretbox.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-42)

  Source: [crypto_secretbox.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6302)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_443ecbd2bfb9e203).

  <a id="reading-method-capi_443ecbd2bfb9e203"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7756)

  -- NaCl compatibility interface ; Requires padding --

  **Call shape [`crypto_secretbox_zerobytes`](../../docs/core_catalog/bindings/crypto.lm2#L7756):**

  ```lm2
  crypto.libsodium\crypto_secretbox_zerobytes()
  ```

  **C implementation:** [crypto_secretbox.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretbox%2Fcrypto_secretbox.c&lang=en#line-18)

  Source: [crypto_secretbox.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-68) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433) · [crypto_secretbox.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretbox.h&lang=en#line-72) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dee361a7066b698f).

  <a id="reading-method-capi_dee361a7066b698f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22565)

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

  **Call shape [`psa_aead_abort`](../../docs/core_catalog/bindings/crypto.lm2#L22565):**

  ```lm2
  crypto.mbedtls\psa_aead_abort(input_operation)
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

  Source: [psa_crypto.c:5633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5633) · [crypto.h:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2821) · [LMX adapter: crypto.lm2:22555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5714df27aa61bc07).

  <a id="reading-method-capi_5714df27aa61bc07"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11188)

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

  **Call shape [`psa_aead_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11188):**

  ```lm2
  crypto.mbedtls\psa_aead_decrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_ciphertext input_ciphertext_length input_plaintext input_plaintext_size input_plaintext_length)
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

  Source: [crypto.h:2136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2136) · [LMX adapter: crypto.lm2:11149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11149) · [crypto.h:2202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2202) · [LMX adapter: crypto.lm2:11149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1ed3d0bde58cbc46).

  <a id="reading-method-capi_1ed3d0bde58cbc46"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18800)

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

  **Call shape [`psa_aead_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18800):**

  ```lm2
  crypto.mbedtls\psa_aead_decrypt_setup(input_operation input_key input_alg)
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

  Source: [psa_crypto.c:5194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5194) · [crypto.h:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2324) · [LMX adapter: crypto.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9a804508be282d55).

  <a id="reading-method-capi_9a804508be282d55"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11231)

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

  **Call shape [`psa_aead_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L11231):**

  ```lm2
  crypto.mbedtls\psa_aead_encrypt(input_key input_alg input_nonce input_nonce_length input_additional_data input_additional_data_length input_plaintext input_plaintext_length input_ciphertext input_ciphertext_size input_ciphertext_length)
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

  Source: [crypto.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2060) · [LMX adapter: crypto.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11192) · [crypto.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2124) · [LMX adapter: crypto.lm2:11192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ab6a32337b55d92d).

  <a id="reading-method-capi_ab6a32337b55d92d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18818)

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

  **Call shape [`psa_aead_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18818):**

  ```lm2
  crypto.mbedtls\psa_aead_encrypt_setup(input_operation input_key input_alg)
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

  Source: [psa_crypto.c:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5186) · [crypto.h:2254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2254) · [LMX adapter: crypto.lm2:18780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c4e9f06ddd23307).

  <a id="reading-method-capi_0c4e9f06ddd23307"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18912)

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

  **Call shape [`psa_aead_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18912):**

  ```lm2
  crypto.mbedtls\psa_aead_finish(input_operation input_ciphertext input_ciphertext_size input_ciphertext_length input_tag input_tag_size input_tag_length)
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

  Source: [psa_crypto.c:5537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5537) · [crypto.h:2652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2652) · [LMX adapter: crypto.lm2:18881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a478072b569e31b1).

  <a id="reading-method-capi_a478072b569e31b1"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18841)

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

  **Call shape [`psa_aead_generate_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18841):**

  ```lm2
  crypto.mbedtls\psa_aead_generate_nonce(input_operation input_nonce input_nonce_size input_nonce_length)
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

  Source: [psa_crypto.c:5237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5237) · [crypto.h:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2390) · [LMX adapter: crypto.lm2:18823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85ead072fec7edea).

  <a id="reading-method-capi_85ead072fec7edea"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20786)

  Return an initial value for an AEAD operation object.

  **Call shape [`psa_aead_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20786):**

  ```lm2
  crypto.mbedtls\psa_aead_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-192) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20780)

  Source: [crypto.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2250) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20780) · [crypto.h:2252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2252) · [LMX adapter: crypto.lm2:20780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_88e4c4dc89cdedee).

  <a id="reading-method-capi_88e4c4dc89cdedee"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L18932)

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

  **Call shape [`psa_aead_set_lengths`](../../docs/core_catalog/bindings/crypto.lm2#L18932):**

  ```lm2
  crypto.mbedtls\psa_aead_set_lengths(input_operation input_ad_length input_plaintext_length)
  ```

  <a id="worked-capi_1f24662b2c8e3974"></a>
  **LMX example · `psa_aead_set_lengths`**

  Call `psa_aead_set_lengths` once and compare the status with the one expected for this case.

  ```lm2
  observed :crypto.mbedtls\psa_status_t crypto.mbedtls\psa_aead_set_lengths(operation ad_length plaintext_length)
  matched :int (observed = expectedStatus)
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

  Source: [psa_crypto.c:5322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5322) · [crypto.h:2469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2469) · [LMX adapter: crypto.lm2:18917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1f24662b2c8e3974).

  <a id="reading-method-capi_1f24662b2c8e3974"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18741)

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

  **Call shape [`psa_aead_set_nonce`](../../docs/core_catalog/bindings/crypto.lm2#L18741):**

  ```lm2
  crypto.mbedtls\psa_aead_set_nonce(input_operation input_nonce input_nonce_length)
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

  Source: [psa_crypto.c:5299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5299) · [crypto.h:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2430) · [LMX adapter: crypto.lm2:18725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18725)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c72fe519f0a209c).

  <a id="reading-method-capi_7c72fe519f0a209c"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L18775)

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

  **Call shape [`psa_aead_update`](../../docs/core_catalog/bindings/crypto.lm2#L18775):**

  ```lm2
  crypto.mbedtls\psa_aead_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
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

  Source: [psa_crypto.c:5449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5449) · [crypto.h:2564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2564) · [LMX adapter: crypto.lm2:18746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18746)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ffb3c0ccbbbd0dc5).

  <a id="reading-method-capi_ffb3c0ccbbbd0dc5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18721)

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

  **Call shape [`psa_aead_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L18721):**

  ```lm2
  crypto.mbedtls\psa_aead_update_ad(input_operation input_input input_input_length)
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

  Source: [psa_crypto.c:5393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5393) · [crypto.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2516) · [LMX adapter: crypto.lm2:18703](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18703)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eaee7d69ca8c9502).

  <a id="reading-method-capi_eaee7d69ca8c9502"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18876)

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

  **Call shape [`psa_aead_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18876):**

  ```lm2
  crypto.mbedtls\psa_aead_verify(input_operation input_plaintext input_plaintext_size input_plaintext_length input_tag input_tag_length)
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

  Source: [psa_crypto.c:5590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-5590) · [crypto.h:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2739) · [LMX adapter: crypto.lm2:18846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18846)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_42cd6bb114231ebc).

  <a id="reading-method-capi_42cd6bb114231ebc"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

### Protected message streams

Stream state links successive messages; push and pull handle sending and receiving.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `k`, `header` | The key is 32 bytes. Init_push creates state and header[24]; the receiver passes that header to init_pull with the same key. |
| `m`, `mlen`, `c`, `clen`, `mlen_p`, `clen_p` | Push reads a message and adds 17 bytes to ciphertext; pull recovers plaintext. Lengths are bytes, and *_p pointers receive written sizes. |
| `ad`, `adlen` | Additional data is authenticated for an individual message; pull receives the same bytes. |
| `tag`, `tag_p` | This is a message-type tag: MESSAGE, PUSH, REKEY or FINAL. Push takes tag and pull writes tag_p; the MAC is handled within ciphertext. |

- [`crypto.crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7761)

  **Call shape [`crypto_secretstream_xchacha20poly1305_abytes`](../../docs/core_catalog/bindings/crypto.lm2#L7761):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_abytes()
  ```

  <a id="worked-capi_129ebac4408885bd"></a>
  **LMX example · `crypto_secretstream_xchacha20poly1305_abytes`**

  How much space does a hexadecimal display of `crypto_secretstream_xchacha20poly1305_abytes()` bytes take?

  ```lm2
  size_t:
      bytes := crypto.libsodium\crypto_secretstream_xchacha20poly1305_abytes()
      hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [secretstream_xchacha20poly1305.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-271)

  Source: [crypto_secretstream_xchacha20poly1305.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-20) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_129ebac4408885bd).

  <a id="reading-method-capi_129ebac4408885bd"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7766)

  **Call shape [`crypto_secretstream_xchacha20poly1305_headerbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7766):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_headerbytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-277)

  Source: [crypto_secretstream_xchacha20poly1305.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2626b7d5dec43b92).

  <a id="reading-method-capi_2626b7d5dec43b92"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3133)

  **Call shape [`crypto_secretstream_xchacha20poly1305_init_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3133):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_init_pull(input_state input_header input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-68)

  Source: [crypto_secretstream_xchacha20poly1305.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-86) · [LMX adapter: crypto.lm2:3123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_53d0f60891f050ae).

  <a id="reading-method-capi_53d0f60891f050ae"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3198)

  **Call shape [`crypto_secretstream_xchacha20poly1305_init_push`](../../docs/core_catalog/bindings/crypto.lm2#L3198):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_init_push(input_state input_header input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-43)

  Source: [crypto_secretstream_xchacha20poly1305.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-71) · [LMX adapter: crypto.lm2:3187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b64db7543d27a40d).

  <a id="reading-method-capi_b64db7543d27a40d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7771)

  **Call shape [`crypto_secretstream_xchacha20poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7771):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_keybytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-283)

  Source: [crypto_secretstream_xchacha20poly1305.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_94231f0d2a95bb91).

  <a id="reading-method-capi_94231f0d2a95bb91"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8596)

  **Call shape [`crypto_secretstream_xchacha20poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8596):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_keygen(input_k)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-36)

  Source: [crypto_secretstream_xchacha20poly1305.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-66) · [LMX adapter: crypto.lm2:8591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e7e41a104bdb9b2b).

  <a id="reading-method-capi_e7e41a104bdb9b2b"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7776)

  **Call shape [`crypto_secretstream_xchacha20poly1305_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7776):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_messagebytes_max()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-289)

  Source: [crypto_secretstream_xchacha20poly1305.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a015ac5d27bc007).

  <a id="reading-method-capi_2a015ac5d27bc007"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3158)

  **Call shape [`crypto_secretstream_xchacha20poly1305_pull`](../../docs/core_catalog/bindings/crypto.lm2#L3158):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_pull(input_state input_m input_mlen_p input_tag_p input_c input_clen input_ad input_adlen)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-180)

  Source: [crypto_secretstream_xchacha20poly1305.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-93) · [LMX adapter: crypto.lm2:3138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_152e09fea7aeacef).

  <a id="reading-method-capi_152e09fea7aeacef"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3182)

  **Call shape [`crypto_secretstream_xchacha20poly1305_push`](../../docs/core_catalog/bindings/crypto.lm2#L3182):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_push(input_state input_c input_clen_p input_m input_mlen input_ad input_adlen input_tag)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-111)

  Source: [crypto_secretstream_xchacha20poly1305.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-78) · [LMX adapter: crypto.lm2:3163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3163)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b24ee97ff44b32cc).

  <a id="reading-method-capi_b24ee97ff44b32cc"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8196)

  **Call shape [`crypto_secretstream_xchacha20poly1305_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8196):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_rekey(input_state)
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-83)

  Source: [crypto_secretstream_xchacha20poly1305.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-101) · [LMX adapter: crypto.lm2:8192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ca372a9e9888eb6f).

  <a id="reading-method-capi_ca372a9e9888eb6f"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7781)

  **Call shape [`crypto_secretstream_xchacha20poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7781):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_statebytes()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-265)

  Source: [crypto_secretstream_xchacha20poly1305.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-63) · [LMX adapter: crypto.lm2:6433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6433)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9803c6142137e14e).

  <a id="reading-method-capi_9803c6142137e14e"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8058)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_final`](../../docs/core_catalog/bindings/crypto.lm2#L8058):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_final()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-313)

  Source: [crypto_secretstream_xchacha20poly1305.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-54) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9df39aa25ba84d7d).

  <a id="reading-method-capi_9df39aa25ba84d7d"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8063)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_message`](../../docs/core_catalog/bindings/crypto.lm2#L8063):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_message()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-295)

  Source: [crypto_secretstream_xchacha20poly1305.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-40) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_922c8d4c5faac1d5).

  <a id="reading-method-capi_922c8d4c5faac1d5"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8068)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_push`](../../docs/core_catalog/bindings/crypto.lm2#L8068):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_push()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-301)

  Source: [crypto_secretstream_xchacha20poly1305.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-44) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8c73247af09ee71).

  <a id="reading-method-capi_f8c73247af09ee71"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

- [`crypto.crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8073)

  **Call shape [`crypto_secretstream_xchacha20poly1305_tag_rekey`](../../docs/core_catalog/bindings/crypto.lm2#L8073):**

  ```lm2
  crypto.libsodium\crypto_secretstream_xchacha20poly1305_tag_rekey()
  ```

  **C implementation:** [secretstream_xchacha20poly1305.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_secretstream%2Fxchacha20poly1305%2Fsecretstream_xchacha20poly1305.c&lang=en#line-307)

  Source: [crypto_secretstream_xchacha20poly1305.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_secretstream_xchacha20poly1305.h&lang=en#line-48) · [LMX adapter: crypto.lm2:8053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac611aa1cc7f12b6).

  <a id="reading-method-capi_ac611aa1cc7f12b6"></a>

  [Explore: How encryption protects messages and why nonces matter](../read.html?doc=html/reading/encryption.en.md&lang=en)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
