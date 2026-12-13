# Cryptographic hashes

Cryptographic hashes — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A hash maps an arbitrary-length message to a result of a defined size. A one-shot operation accepts the entire input; a streaming operation uses state and successive chunks. Output size and keyed operation depend on the selected family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-hashing"></a>
## Cryptographic hashes

### BLAKE2 and configurable hashing

Family parameters select the output size; keyed forms also accept a key.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state` | BLAKE2b state; init fixes hash length and key, update adds chunks, and final writes the result. |
| `message`, `message_size`, `in`, `inlen` | Input bytes and message length in bytes. |
| `hash`, `hash_size`, `out`, `outlen` | A result buffer of the selected length. Monocypher permits 1…64 bytes; libsodium generichash bounds come from bytes_min/bytes_max. |
| `key`, `key_size`, `keylen`, `k`, `salt`, `personal` | An optional key enables keyed hashing; salt/personal are separate fixed BLAKE2b fields. Sizes come from arguments or the family’s size functions. |

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26317)

  **Call shape [`crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L26317):**

  ```lm2
  crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-650)

  Source: [monocypher.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-126) · [LMX adapter: crypto.lm2:26306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26306)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_5e60129d361b6c2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:126 (monocypher: crypto_blake2b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-126) · [LMX adapter: crypto.lm2:26306](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26306)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-blake2b-stream.lm3&lang=en&ref=main#line-1)

- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L26064)

  **Call shape [`crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L26064):**

  ```lm2
  crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
  ```

  **C implementation:** [monocypher.c:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-628)

  Source: [monocypher.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-149) · [LMX adapter: crypto.lm2:26057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26057)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_c2e3c77fe7175bf2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:149 (monocypher: crypto_blake2b_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-149) · [LMX adapter: crypto.lm2:26057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26057)

- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L26076)

  **Call shape [`crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L26076):**

  ```lm2
  crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
  ```

  **C implementation:** [monocypher.c:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-555)

  Source: [monocypher.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-144) · [LMX adapter: crypto.lm2:26069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26069)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_de7d476f373255e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:144 (monocypher: crypto_blake2b_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-144) · [LMX adapter: crypto.lm2:26069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26069)

- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26360)

  **Call shape [`crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L26360):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-640)

  Source: [monocypher.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26345)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8951e2d212bfaa25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:129 (monocypher: crypto_blake2b_keyed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26345)

- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L26092)

  **Call shape [`crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L26092):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
  ```

  **C implementation:** [monocypher.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-531)

  Source: [monocypher.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-145) · [LMX adapter: crypto.lm2:26081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26081)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e88c50881d8249e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:145 (monocypher: crypto_blake2b_keyed_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-145) · [LMX adapter: crypto.lm2:26081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26081)

- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L26052)

  **Call shape [`crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L26052):**

  ```lm2
  crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-560)

  Source: [monocypher.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-147) · [LMX adapter: crypto.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26042)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4e926c77875958ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:147 (monocypher: crypto_blake2b_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-147) · [LMX adapter: crypto.lm2:26042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26042)

- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5876)

  **Call shape [`crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L5876):**

  ```lm2
  crypto\libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  **C implementation:** [crypto_generichash.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-54)

  Source: [crypto_generichash.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-54) · [LMX adapter: crypto.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5861)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c8a6c632c84db84a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5886)

  **Call shape [`crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L5886):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  **C implementation:** [generichash_blake2b.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-12)

  Source: [crypto_generichash_blake2b.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-73) · [LMX adapter: crypto.lm2:5861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5861)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d806aa9ec556a34b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260)

  **Call shape [`crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes()
  ```

  **C implementation:** [generichash_blake2.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-15)

  Source: [crypto_generichash_blake2b.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-47) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_72b3843556087515).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7265)

  **Call shape [`crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7265):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_max()
  ```

  **C implementation:** [generichash_blake2.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-10)

  Source: [crypto_generichash_blake2b.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-43) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f9e82d6aa8a7d7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7270)

  **Call shape [`crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7270):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_min()
  ```

  **C implementation:** [generichash_blake2.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-5)

  Source: [crypto_generichash_blake2b.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-39) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e6b416c7ee16636b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L3049)

  **Call shape [`crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L3049):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
  ```

  **C implementation:** [generichash_blake2b.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-104)

  Source: [crypto_generichash_blake2b.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-110) · [LMX adapter: crypto.lm2:3040](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3040)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3f4abf1f7e8a0eb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L3021)

  **Call shape [`crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L3021):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
  ```

  **C implementation:** [generichash_blake2b.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-46)

  Source: [crypto_generichash_blake2b.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-90) · [LMX adapter: crypto.lm2:3010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3010)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48d556df15562733).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L3005)

  **Call shape [`crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L3005):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
  ```

  **C implementation:** [generichash_blake2b.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-69)

  Source: [crypto_generichash_blake2b.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-96) · [LMX adapter: crypto.lm2:2990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2990)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_09290d29072afe9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275)

  **Call shape [`crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes()
  ```

  **C implementation:** [generichash_blake2.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-30)

  Source: [crypto_generichash_blake2b.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-59) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_37e756dafb32657b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Call shape [`crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7280):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_max()
  ```

  **C implementation:** [generichash_blake2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-25)

  Source: [crypto_generichash_blake2b.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-55) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9615c21f0ae27bdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Call shape [`crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7285):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
  ```

  **C implementation:** [generichash_blake2.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-20)

  Source: [crypto_generichash_blake2b.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-51) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5cf782cf8c7c8182).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8814)

  **Call shape [`crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8814):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keygen(input_k)
  ```

  **C implementation:** [generichash_blake2.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-52)

  Source: [crypto_generichash_blake2b.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-115) · [LMX adapter: crypto.lm2:8810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8810)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2df59edb54659bf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Call shape [`crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_personalbytes()
  ```

  **C implementation:** [generichash_blake2.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-40)

  Source: [crypto_generichash_blake2b.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-67) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bde5f69321a76126).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5856)

  **Call shape [`crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5856):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
  ```

  **C implementation:** [generichash_blake2b.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-28)

  Source: [crypto_generichash_blake2b.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-80) · [LMX adapter: crypto.lm2:5837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5837)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4063df9357bae65c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295)

  **Call shape [`crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7295):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_saltbytes()
  ```

  **C implementation:** [generichash_blake2.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-35)

  Source: [crypto_generichash_blake2b.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-63) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cdcf74da9d8e831e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7300)

  **Call shape [`crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7300):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_statebytes()
  ```

  **C implementation:** [generichash_blake2.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fgenerichash_blake2.c&lang=en#line-45)

  Source: [crypto_generichash_blake2b.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-70) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e71cf5c8a43e194).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L3035)

  **Call shape [`crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L3035):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
  ```

  **C implementation:** [generichash_blake2b.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fblake2b%2Fref%2Fgenerichash_blake2b.c&lang=en#line-95)

  Source: [crypto_generichash_blake2b.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash_blake2b.h&lang=en#line-104) · [LMX adapter: crypto.lm2:3026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54f52e316d308e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7305)

  **Call shape [`crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7305):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes()
  ```

  <a id="worked-capi_28e5aa1bee01d7ed"></a>
  **LMX example · `crypto_generichash_bytes`**

  How much space does a hexadecimal display of `crypto_generichash_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_generichash_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_generichash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-18)

  Source: [crypto_generichash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_28e5aa1bee01d7ed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7310)

  **Call shape [`crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7310):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_max()
  ```

  **C implementation:** [crypto_generichash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-12)

  Source: [crypto_generichash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a17499bfce61233).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7315)

  **Call shape [`crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7315):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_min()
  ```

  **C implementation:** [crypto_generichash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-6)

  Source: [crypto_generichash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63f80d14249275be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L3093)

  **Call shape [`crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L3093):**

  ```lm2
  crypto\libsodium\crypto_generichash_final(input_state input_out input_outlen)
  ```

  **C implementation:** [crypto_generichash.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-80)

  Source: [crypto_generichash.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-72) · [LMX adapter: crypto.lm2:3084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3084)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55211ebc650d742e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L3065)

  **Call shape [`crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L3065):**

  ```lm2
  crypto\libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
  ```

  **C implementation:** [crypto_generichash.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-62)

  Source: [crypto_generichash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-60) · [LMX adapter: crypto.lm2:3054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3054)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ae3b449211c373f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7320)

  **Call shape [`crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7320):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes()
  ```

  **C implementation:** [crypto_generichash.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-36)

  Source: [crypto_generichash.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-38) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a6440a958585e948).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7325)

  **Call shape [`crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7325):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_max()
  ```

  **C implementation:** [crypto_generichash.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-30)

  Source: [crypto_generichash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98b5e18c9b1476f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7330)

  **Call shape [`crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7330):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_min()
  ```

  **C implementation:** [crypto_generichash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-24)

  Source: [crypto_generichash.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5aa1648340c067c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8805)

  **Call shape [`crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8805):**

  ```lm2
  crypto\libsodium\crypto_generichash_keygen(input_k)
  ```

  **C implementation:** [crypto_generichash.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-88)

  Source: [crypto_generichash.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-77) · [LMX adapter: crypto.lm2:8801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8801)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de3b10edf5ccb5fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6638)

  **Call shape [`crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6638):**

  ```lm2
  crypto\libsodium\crypto_generichash_primitive()
  ```

  **C implementation:** [crypto_generichash.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-42)

  Source: [crypto_generichash.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b43a6c244ba6260).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7335)

  **Call shape [`crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7335):**

  ```lm2
  crypto\libsodium\crypto_generichash_statebytes()
  ```

  **C implementation:** [crypto_generichash.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-48)

  Source: [crypto_generichash.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-51) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f36cc9305a2e29d3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L3079)

  **Call shape [`crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L3079):**

  ```lm2
  crypto\libsodium\crypto_generichash_update(input_state input_in input_inlen)
  ```

  **C implementation:** [crypto_generichash.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_generichash%2Fcrypto_generichash.c&lang=en#line-71)

  Source: [crypto_generichash.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_generichash.h&lang=en#line-66) · [LMX adapter: crypto.lm2:3070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a56ccc7ef5044c09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Hash contexts and hash verification

Shared operations select an algorithm, accumulate input and obtain or compare the result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Hash state retains a computation between update and finish; clone takes separate source and destination. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | An identifier or descriptor selects the hash; Mbed TLS setup uses hmac to prepare HMAC support in the context. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Input is bytes with a length or a file path. RIPEMD-160 internal_process takes one full block. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish writes a hash into a buffer of explicit capacity; compare/verify reads the expected hash. Hash_length reports the length or supplies it in verify form. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4277)

  **Call shape [`crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4277):**

  ```lm2
  crypto\libsodium\crypto_hash(input_out input_in input_inlen)
  ```

  **C implementation:** [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=en#line-11)

  Source: [crypto_hash.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4268) · [crypto_hash.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=en#line-11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5d8e52e8566b5e2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7340)

  **Call shape [`crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7340):**

  ```lm2
  crypto\libsodium\crypto_hash_bytes()
  ```

  **C implementation:** [crypto_hash.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=en#line-5)

  Source: [crypto_hash.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00579edfd8132c1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6643)

  **Call shape [`crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6643):**

  ```lm2
  crypto\libsodium\crypto_hash_primitive()
  ```

  **C implementation:** [crypto_hash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fcrypto_hash.c&lang=en#line-18)

  Source: [crypto_hash.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d349983683efb6ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L19060)

  RIPEMD-160 process data block (internal use only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L19060):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_ripemd160_process(input_ctx input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Process one block

  </details>

  **C implementation:** [ripemd160.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-69)

  Source: [ripemd160.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-66) · [ripemd160.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-97) · [LMX adapter: crypto.lm2:19051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19051)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_505a6f56bf5019c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L13827)

  This function calculates the message-digest of a buffer, with respect to a configurable message-digest algorithm in a single call.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L13827):**

  ```lm2
  crypto\mbedtls\mbedtls_md(input_md_info input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The result is calculated as
  Output = message_digest(input buffer).

  </details>

  **C implementation:** [md.c:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-685)

  Source: [md.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-318) · [LMX adapter: crypto.lm2:13813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13813) · [md.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-337) · [LMX adapter: crypto.lm2:13813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13813)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c3918559f4ddfa8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17983)

  This function clones the state of a message-digest context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification failure.
  #MBEDTLS_ERR_MD_FEATURE_UNAVAILABLE if both contexts are
  not using the same engine. This can be avoided by moving
  the call to psa_crypto_init() before the first call to
  mbedtls_md_setup().

  **Call shape [`mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17983):**

  ```lm2
  crypto\mbedtls\mbedtls_md_clone(input_dst input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: You must call mbedtls_md_setup() on `dst` before calling
  this function.

  note: The two contexts must have the same type,
  for example, both are SHA-256.

  warning: This function clones the message-digest state, not the
  HMAC state.

  </details>

  **C implementation:** [md.c:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-334)

  Source: [md.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-199) · [LMX adapter: crypto.lm2:17972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17972) · [md.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-223) · [LMX adapter: crypto.lm2:17972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17972)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e900febdba2aac9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L13700)

  This function calculates the message-digest checksum result of the contents of the provided file.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_FILE_IO_ERROR on an I/O error accessing
  the file pointed by `path.`
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` was NULL.

  **Call shape [`mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L13700):**

  ```lm2
  crypto\mbedtls\mbedtls_md_file(input_md_info input_path input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The result is calculated as
  Output = message_digest(file contents).

  </details>

  **C implementation:** [md.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-919)

  Source: [md.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-389) · [LMX adapter: crypto.lm2:13688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13688) · [md.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-407) · [LMX adapter: crypto.lm2:13688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_019bd87bfba84611).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18015)

  This function finishes the digest operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18015):**

  ```lm2
  crypto\mbedtls\mbedtls_md_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this function after a call to mbedtls_md_starts(),
  followed by any number of calls to mbedtls_md_update().
  Afterwards, you may either clear the context with
  mbedtls_md_free(), or call mbedtls_md_starts() to reuse
  the context for another digest operation with the same
  algorithm.

  </details>

  **C implementation:** [md.c:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-627)

  Source: [md.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-297) · [LMX adapter: crypto.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18006) · [md.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-316) · [LMX adapter: crypto.lm2:18006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18006)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2421f501f242ae0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L23724)

  This function clears the internal structure of `ctx` and frees any embedded internal structure, but does not free ctx itself.

  **Upstream usage excerpt:**

  ```c
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
      mbedtls_platform_zeroize(out, sizeof(out));

      return ret;
  }

  int main(void)
  {
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L23724):**

  ```lm2
  crypto\mbedtls\mbedtls_md_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If you have called mbedtls_md_setup() on `ctx`, you must
  call mbedtls_md_free() when you are no longer using the
  context.
  Calling this function if you have previously
  called mbedtls_md_init() and nothing else is optional.
  You must not call this function if you have not called
  mbedtls_md_init().

  </details>

  **C implementation:** [md.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-261)

  Source: [md.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-161) · [LMX adapter: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23717) · [md.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-174) · [LMX adapter: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23717)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_934cceda0091a734).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22806)

  This function returns the name of the message digest for the message-digest information structure given.

  **Result:** The name of the message digest.

  **Call shape [`mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22806):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_name(input_md_info)
  ```

  **C implementation:** [md.c:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-893)

  Source: [md.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-364) · [LMX adapter: crypto.lm2:22799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22799) · [md.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-373) · [LMX adapter: crypto.lm2:22799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22799)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b0e70bda7841c6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L22828)

  This function extracts the message-digest size from the message-digest information structure.

  **Result:** The size of the message-digest output in Bytes.

  **Upstream usage excerpt:**

  ```c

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
  print_buf("msg2", out, mbedtls_md_get_size(info));
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L22828):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size(input_md_info)
  ```

  **C implementation:** [md.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-746)

  Source: [md.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-226) · [LMX adapter: crypto.lm2:22821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22821) · [md.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-235) · [LMX adapter: crypto.lm2:22821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22821)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4febc6afb8366bc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10961)

  This function gives the message-digest size associated to message-digest type.

  **Result:** The size of the message-digest output in Bytes,
  or 0 if the message-digest type is not known.

  **Call shape [`mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10961):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size_from_type(input_md_type)
  ```

  <a id="worked-capi_3526697e9aa236d2"></a>
  **LMX example · `mbedtls_md_get_size_from_type`**

  Compare the result of `mbedtls_md_get_size_from_type` with a reference value `expected` of the same type.

  ```lm2
  uchar: observed := crypto\mbedtls\mbedtls_md_get_size_from_type(md_type)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-246) · [LMX adapter: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10954)

  Source: [md.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-237) · [LMX adapter: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10954) · [md.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-246) · [LMX adapter: crypto.lm2:10954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3526697e9aa236d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22817)

  This function extracts the message-digest type from the message-digest information structure.

  **Result:** The type of the message digest.

  **Call shape [`mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22817):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_type(input_md_info)
  ```

  **C implementation:** [md.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-755)

  Source: [md.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-251) · [LMX adapter: crypto.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22810) · [md.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-260) · [LMX adapter: crypto.lm2:22810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22810)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f53116bade0c7f97).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L22794)

  This function returns the message-digest information from the given context.

  **Result:** The message-digest information associated with `ctx.`
  `NULL` if `ctx` is `NULL.`

  **Call shape [`mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L22794):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_ctx(input_ctx)
  ```

  **C implementation:** [md.c:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-908)

  Source: [md.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-375) · [LMX adapter: crypto.lm2:22786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22786) · [md.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-385) · [LMX adapter: crypto.lm2:22786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22786)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8d94da08f2801f0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10042)

  This function returns the message-digest information associated with the given digest name.

  **Result:** The message-digest information associated with `md_name.`
  NULL if the associated message-digest information is not found.

  **Call shape [`mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10042):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_string(input_md_name)
  ```

  **C implementation:** [md.c:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-878)

  Source: [md.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-353) · [LMX adapter: crypto.lm2:10034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10034) · [md.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-362) · [LMX adapter: crypto.lm2:10034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10034)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7c435961b900b46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10950)

  This function returns the message-digest information associated with the given digest type.

  **Result:** The message-digest information associated with `md_type.`
  NULL if the associated message-digest information is not found.

  **Upstream usage excerpt:**

  ```c

  mbedtls_md_init(&ctx);

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10950):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_type(input_md_type)
  ```

  **C implementation:** [md.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-139)

  Source: [md.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-140) · [LMX adapter: crypto.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10942) · [md.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-149) · [LMX adapter: crypto.lm2:10942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0075fb115fb5cc43).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731)

  This function initializes a message-digest context without binding it to a particular message-digest algorithm.

  **Upstream usage excerpt:**

  ```c
  const mbedtls_md_type_t alg = MBEDTLS_MD_SHA256;
  unsigned char out[MBEDTLS_MD_MAX_SIZE]; // safe but not optimal

  mbedtls_md_context_t ctx;

  mbedtls_md_init(&ctx);

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731):**

  ```lm2
  crypto\mbedtls\mbedtls_md_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function should always be called first. It prepares the
  context for mbedtls_md_setup() for binding it to a
  message-digest algorithm.

  </details>

  **C implementation:** [md.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-255)

  Source: [md.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-151) · [LMX adapter: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23717) · [md.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-159) · [LMX adapter: crypto.lm2:23717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23717)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_636b128c08ddfed9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L21911)

  This function returns the list of digests supported by the generic digest module.

  **Result:** A statically allocated array of digests. Each element
  in the returned list is an integer belonging to the
  message-digest enumeration #mbedtls_md_type_t.
  The last entry is 0.

  **Call shape [`mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L21911):**

  ```lm2
  crypto\mbedtls\mbedtls_md_list()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The list starts with the strongest available hashes.

  </details>

  **C implementation:** [md.c:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-830)

  Source: [md.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-340) · [LMX adapter: crypto.lm2:21896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21896) · [md.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-351) · [LMX adapter: crypto.lm2:21896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21896)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d052f623c320b3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10938)

  This function returns the PSA algorithm identifier associated with the given digest type.

  **Result:** The PSA algorithm identifier associated with `md_type`,
  regardless of whether it is supported or not.

  **Call shape [`mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10938):**

  ```lm2
  crypto\mbedtls\mbedtls_md_psa_alg_from_type(input_md_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: If `md_type` is `MBEDTLS_MD_NONE`, this function will
  not return `PSA_ALG_NONE`, but an invalid algorithm.

  warning: This function does not check if the algorithm is
  supported, it always returns the corresponding identifier.

  </details>

  **Implementation in header:** [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-121) · [LMX adapter: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10931)

  Source: [psa_util.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-106) · [LMX adapter: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10931) · [psa_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-121) · [LMX adapter: crypto.lm2:10931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5439f7bf1522f2cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18001)

  This function selects the message digest algorithm to use, and allocates internal structures.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.
  #MBEDTLS_ERR_MD_ALLOC_FAILED on memory-allocation failure.

  **Upstream usage excerpt:**

  ```c
  mbedtls_md_init(&ctx);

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

  **Call shape [`mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L18001):**

  ```lm2
  crypto\mbedtls\mbedtls_md_setup(input_ctx input_md_info input_hmac)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It should be called after mbedtls_md_init() or
  mbedtls_md_free(). Makes it necessary to call
  mbedtls_md_free() later.

  </details>

  **C implementation:** [md.c:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-418)

  Source: [md.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-177) · [LMX adapter: crypto.lm2:17988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17988) · [md.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-197) · [LMX adapter: crypto.lm2:17988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a5ed46942b97c49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23713)

  This function starts a message-digest computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23713):**

  ```lm2
  crypto\mbedtls\mbedtls_md_starts(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must call this function after setting up the context
  with mbedtls_md_setup(), and before passing data with
  mbedtls_md_update().

  </details>

  **C implementation:** [md.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-510)

  Source: [md.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-262) · [LMX adapter: crypto.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23699) · [md.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-276) · [LMX adapter: crypto.lm2:23699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00245f351c88900d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22178)

  This function returns the given digest type associated with the PSA algorithm identifier.

  **Result:** The MD type associated with `psa_alg`,
  regardless of whether it is supported or not.

  **Call shape [`mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22178):**

  ```lm2
  crypto\mbedtls\mbedtls_md_type_from_psa_alg(input_psa_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function does not check if the algorithm is
  supported, it always returns the corresponding identifier.

  </details>

  **Implementation in header:** [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-138) · [LMX adapter: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22171)

  Source: [psa_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-126) · [LMX adapter: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22171) · [psa_util.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-138) · [LMX adapter: crypto.lm2:22171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f76792e9abcce007).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17926)

  This function feeds an input buffer into an ongoing message-digest computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17926):**

  ```lm2
  crypto\mbedtls\mbedtls_md_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must call mbedtls_md_starts() before calling this
  function. You may call this function multiple times.
  Afterwards, call mbedtls_md_finish().

  </details>

  **C implementation:** [md.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd.c&lang=en#line-571)

  Source: [md.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-278) · [LMX adapter: crypto.lm2:17906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17906) · [md.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd.h&lang=en#line-295) · [LMX adapter: crypto.lm2:17906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17906)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f1433d950cf3449).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L11798)

  Output = RIPEMD-160( input buffer )

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L11798):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160(input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  output = RIPEMD-160( input buffer )

  </details>

  **C implementation:** [ripemd160.c:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-373)

  Source: [ripemd160.c:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-370) · [ripemd160.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-108) · [LMX adapter: crypto.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d092b325eaa8d1b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19088)

  Clone (the state of) a RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19088):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_clone(input_dst input_src)
  ```

  **C implementation:** [ripemd160.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-42)

  Source: [ripemd160.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-55) · [LMX adapter: crypto.lm2:19081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19081) · [ripemd160.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-61) · [LMX adapter: crypto.lm2:19081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9a20283a3565c8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19102)

  RIPEMD-160 final digest

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19102):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_finish(input_ctx input_output)
  ```

  **C implementation:** [ripemd160.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-327)

  Source: [ripemd160.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-86) · [LMX adapter: crypto.lm2:19093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19093) · [ripemd160.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-94) · [LMX adapter: crypto.lm2:19093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19093)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee0abe73fa8af672).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L23913)

  Clear RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L23913):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_free(input_ctx)
  ```

  **C implementation:** [ripemd160.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-33)

  Source: [ripemd160.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-48) · [LMX adapter: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23908) · [ripemd160.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-53) · [LMX adapter: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23908)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_87b47935e48c4321).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L23919)

  Initialize RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L23919):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The RIPEMD-160 algorithm was designed by RIPE in 1996
  http://homes.esat.kuleuven.be/~bosselae/mbedtls_ripemd160.html
  http://ehash.iaik.tugraz.at/wiki/RIPEMD-160

  </details>

  **C implementation:** [ripemd160.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-28)

  Source: [ripemd160.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-8) · [ripemd160.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-41) · [LMX adapter: crypto.lm2:23908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23908)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2f953e9a54d93e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_self_test(input_verbose)
  ```

  **C implementation:** [ripemd160.c:446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-446)

  Source: [ripemd160.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-443) · [ripemd160.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-123) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_58d28472cbd6864e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23904)

  RIPEMD-160 context setup

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23904):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_starts(input_ctx)
  ```

  **C implementation:** [ripemd160.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-51)

  Source: [ripemd160.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-64) · [LMX adapter: crypto.lm2:23897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23897) · [ripemd160.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-71) · [LMX adapter: crypto.lm2:23897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23897)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1c1ba001f42cc30f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L19076)

  RIPEMD-160 process buffer

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L19076):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_update(input_ctx input_input input_ilen)
  ```

  **C implementation:** [ripemd160.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fripemd160.c&lang=en#line-266)

  Source: [ripemd160.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-73) · [LMX adapter: crypto.lm2:19065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19065) · [ripemd160.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fripemd160.h&lang=en#line-82) · [LMX adapter: crypto.lm2:19065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19065)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0149aca2a0c79e4d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22167)

  Check if PSA is capable of handling the specified hash algorithm.

  **Result:** 1 if the PSA can handle `hash_alg`, 0 otherwise.

  **Call shape [`psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L22167):**

  ```lm2
  crypto\mbedtls\psa_can_do_hash(input_hash_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This means that PSA core was built with the corresponding PSA_WANT_ALG_xxx
  set and that psa_crypto_init has already been called.

  note: When using the built-in version of the PSA core (i.e.
  #MBEDTLS_PSA_CRYPTO_C is set), for now, this function only checks
  the state of the driver subsystem, not the algorithm.
  This might be improved in the future.

  </details>

  **C implementation:** [psa_crypto.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-287)

  Source: [crypto_extra.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-766) · [LMX adapter: crypto.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22160) · [crypto_extra.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-780) · [LMX adapter: crypto.lm2:22160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc6d82ccbdc14de7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24071)

  Abort a hash operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24071):**

  ```lm2
  crypto\mbedtls\psa_hash_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Aborting an operation frees all associated resources except for the
  operation structure itself. Once aborted, the operation object
  can be reused for another operation by calling
  psa_hash_setup() again.

  You may call this function any time after the operation object has
  been initialized by one of the methods described in #psa_hash_operation_t.

  In particular, calling psa_hash_abort() after the operation has been
  terminated by a call to psa_hash_abort(), psa_hash_finish() or
  psa_hash_verify() is safe and has no effect.

  </details>

  **C implementation:** [psa_crypto.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2377)

  Source: [crypto.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1121) · [LMX adapter: crypto.lm2:24061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24061) · [crypto.h:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1146) · [LMX adapter: crypto.lm2:24061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9702a6908145c2a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L14338)

  Clone a hash operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE
  The `source_operation` state is not valid (it must be active), or
  the `target_operation` state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L14338):**

  ```lm2
  crypto\mbedtls\psa_hash_clone(input_source_operation input_target_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function copies the state of an ongoing hash operation to
  a new operation object. In other words, this function is equivalent
  to calling psa_hash_setup() on `target_operation` with the same
  algorithm that `source_operation` was set up for, then
  psa_hash_update() on `target_operation` with the same input that
  that was passed to `source_operation.` After this function returns, the
  two objects are independent, i.e. subsequent calls involving one of
  the objects do not affect the other object.

  </details>

  **C implementation:** [psa_crypto.c:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2597)

  Source: [crypto.h:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1148) · [LMX adapter: crypto.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14323) · [crypto.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1175) · [LMX adapter: crypto.lm2:14323](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8e3aed226ba5b25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L12814)

  Calculate the hash (digest) of a message and compare it with a reference value.

  **Result:** #PSA_SUCCESS
  The expected hash is identical to the actual hash of the input.
  #PSA_ERROR_INVALID_SIGNATURE
  The hash of the message was calculated successfully, but it
  differs from the expected hash.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L12814):**

  ```lm2
  crypto\mbedtls\psa_hash_compare(input_alg input_input input_input_length input_hash input_hash_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alg is not supported or is not a hash algorithm.
  input_length or `hash_length` do not match the hash size for `alg`

  </details>

  **C implementation:** [psa_crypto.c:2554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2554)

  Source: [crypto.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-882) · [LMX adapter: crypto.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12792) · [crypto.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-910) · [LMX adapter: crypto.lm2:12792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12792)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee3e5344a7eb90cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12842)

  Calculate the hash (digest) of a message.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L12842):**

  ```lm2
  crypto\mbedtls\psa_hash_compute(input_alg input_input input_input_length input_hash input_hash_size input_hash_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  alg is not supported or is not a hash algorithm.
  hash_size is too small

  note: To verify the hash of a message against an
  expected value, use psa_hash_compare() instead.

  </details>

  **C implementation:** [psa_crypto.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2527)

  Source: [crypto.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-844) · [LMX adapter: crypto.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12819) · [crypto.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-875) · [LMX adapter: crypto.lm2:12819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c525885a58630df9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20313)

  Finish the calculation of the hash of a message.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `hash` buffer is too small. You can determine a
  sufficient buffer size by calling #PSA_HASH_LENGTH(`alg`)
  where `alg` is the hash algorithm that is calculated.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20313):**

  ```lm2
  crypto\mbedtls\psa_hash_finish(input_operation input_hash input_hash_size input_hash_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_hash_setup() before calling this function.
  This function calculates the hash of the message formed by concatenating
  the inputs passed to preceding calls to psa_hash_update().

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_hash_abort().

  warning: Applications should not call this function if they expect
  a specific value for the hash. Call psa_hash_verify() instead.
  Beware that comparing integrity or authenticity data such as
  hash values with a function such as `memcmp` is risky
  because the time taken by the comparison may leak information
  about the hashed data which could allow an attacker to guess
  a valid hash and thereby bypass security controls.

  </details>

  **C implementation:** [psa_crypto.c:2472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2472)

  Source: [crypto.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1034) · [LMX adapter: crypto.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20293) · [crypto.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1076) · [LMX adapter: crypto.lm2:20293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8f2d29dde693ab5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L21966)

  Return an initial value for a hash operation object.

  **Call shape [`psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L21966):**

  ```lm2
  crypto\mbedtls\psa_hash_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-89) · [LMX adapter: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21960)

  Source: [crypto.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-952) · [LMX adapter: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21960) · [crypto.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-954) · [LMX adapter: crypto.lm2:21960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21960)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3256e59710e9a325).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20288)

  Set up a multipart hash operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20288):**

  ```lm2
  crypto\mbedtls\psa_hash_setup(input_operation input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sequence of operations to calculate a hash (message digest)
  is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_hash_operation_t, e.g. #PSA_HASH_OPERATION_INIT.
  -# Call psa_hash_setup() to specify the algorithm.
  -# Call psa_hash_update() zero, one or more times, passing a fragment
  of the message each time. The hash that is calculated is the hash
  of the concatenation of these messages in order.
  -# To calculate the hash, call psa_hash_finish().
  To compare the hash with an expected value, call psa_hash_verify().

  If an error occurs at any step after a call to psa_hash_setup(), the
  operation will need to be reset by a call to psa_hash_abort(). The
  application may call psa_hash_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_hash_setup(), the application must
  eventually terminate the operation. The following events terminate an
  operation:
  - A successful call to psa_hash_finish() or psa_hash_verify().
  - A call to psa_hash_abort().

  alg is not a supported hash algorithm.
  alg is not a hash algorithm.

  </details>

  **C implementation:** [psa_crypto.c:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2390)

  Source: [crypto.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-956) · [LMX adapter: crypto.lm2:20272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20272) · [crypto.h:1004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1004) · [LMX adapter: crypto.lm2:20272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20272)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b09c6411c0f6635).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L20267)

  Add a message fragment to a multipart hash operation.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L20267):**

  ```lm2
  crypto\mbedtls\psa_hash_update(input_operation input_input input_input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_hash_setup() before calling this function.

  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_hash_abort().

  </details>

  **C implementation:** [psa_crypto.c:2423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2423)

  Source: [crypto.h:1007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1007) · [LMX adapter: crypto.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20252) · [crypto.h:1030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1030) · [LMX adapter: crypto.lm2:20252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9cad265ab36544c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20248)

  Finish the calculation of the hash of a message and compare it with an expected value.

  **Result:** #PSA_SUCCESS
  The expected hash is identical to the actual hash of the message.
  #PSA_ERROR_INVALID_SIGNATURE
  The hash of the message was calculated successfully, but it
  differs from the expected hash.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L20248):**

  ```lm2
  crypto\mbedtls\psa_hash_verify(input_operation input_hash input_hash_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_hash_setup() before calling this function.
  This function calculates the hash of the message formed by concatenating
  the inputs passed to preceding calls to psa_hash_update(). It then
  compares the calculated hash with the expected hash passed as a
  parameter to this function.

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_hash_abort().

  note: Implementations shall make the best effort to ensure that the
  comparison between the actual hash and the expected hash is performed
  in constant time.

  </details>

  **C implementation:** [psa_crypto.c:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2490)

  Source: [crypto.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1081) · [LMX adapter: crypto.lm2:20231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20231) · [crypto.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1117) · [LMX adapter: crypto.lm2:20231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9f77cb9a0e6312e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-2

SHA-256 and SHA-512 have separate state and output sizes; update accepts the next input chunk.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | State of the selected SHA-2 variant; clone copies an intermediate computation. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update reads the next bytes; internal_process takes a full block: 64 bytes for SHA-256 and 128 for SHA-512. |
| `is224`, `is384`, `output`, `out` | Is224 selects SHA-224 instead of SHA-256, and is384 selects SHA-384 instead of SHA-512. Follow the function’s output-buffer contract: SHA-256 APIs declare 32 bytes, and SHA-512 APIs declare 64. |
| `verbose` | A nonzero value enables detailed self-test output. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4284)

  **Call shape [`crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4284):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256(input_out input_in input_inlen)
  ```

  **C implementation:** [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-246)

  Source: [crypto_hash_sha256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-38) · [LMX adapter: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4268) · [hash_sha256_cp.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_95f857204b37b4fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7345)

  **Call shape [`crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7345):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_bytes()
  ```

  <a id="worked-capi_b69266aa468fc95e"></a>
  **LMX example · `crypto_hash_sha256_bytes`**

  How much space does a hexadecimal display of `crypto_hash_sha256_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_hash_sha256_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [hash_sha256.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=en#line-4)

  Source: [crypto_hash_sha256.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-35) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b69266aa468fc95e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3119)

  **Call shape [`crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3119):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_final(input_state input_out)
  ```

  **C implementation:** [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-233)

  Source: [crypto_hash_sha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-52) · [LMX adapter: crypto.lm2:3112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3112) · [hash_sha256_cp.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ea5d2941a3f7f43c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8478)

  **Call shape [`crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8478):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_init(input_state)
  ```

  **C implementation:** [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-177)

  Source: [crypto_hash_sha256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-42) · [LMX adapter: crypto.lm2:8473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8473) · [hash_sha256_cp.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f366ff213529d8d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7350)

  **Call shape [`crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7350):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_statebytes()
  ```

  **C implementation:** [hash_sha256.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fhash_sha256.c&lang=en#line-10)

  Source: [crypto_hash_sha256.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-31) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0f0c8c4409573354).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3107)

  **Call shape [`crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3107):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-191)

  Source: [crypto_hash_sha256.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha256.h&lang=en#line-46) · [LMX adapter: crypto.lm2:3098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3098) · [hash_sha256_cp.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha256%2Fcp%2Fhash_sha256_cp.c&lang=en#line-191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df6c8df17efedd20).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4305)

  **Call shape [`crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L4305):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512(input_out input_in input_inlen)
  ```

  **C implementation:** [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-274)

  Source: [crypto_hash_sha512.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-38) · [LMX adapter: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4268) · [hash_sha512_cp.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e9838d728a64b785).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7375)

  **Call shape [`crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7375):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_bytes()
  ```

  **C implementation:** [hash_sha512.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=en#line-4)

  Source: [crypto_hash_sha512.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-35) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f051f5c2bcd74c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3199)

  **Call shape [`crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3199):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_final(input_state input_out)
  ```

  **C implementation:** [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-261)

  Source: [crypto_hash_sha512.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-52) · [LMX adapter: crypto.lm2:3192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3192) · [hash_sha512_cp.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e1756a23d8a7cec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8508)

  **Call shape [`crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8508):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_init(input_state)
  ```

  **C implementation:** [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-196)

  Source: [crypto_hash_sha512.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-42) · [LMX adapter: crypto.lm2:8503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8503) · [hash_sha512_cp.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ef79d7b64756e47).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7380)

  **Call shape [`crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7380):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_statebytes()
  ```

  **C implementation:** [hash_sha512.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fhash_sha512.c&lang=en#line-10)

  Source: [crypto_hash_sha512.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-31) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_470548968e84e85f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3187)

  **Call shape [`crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3187):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
  ```

  **C implementation:** [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-211)

  Source: [crypto_hash_sha512.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha512.h&lang=en#line-46) · [LMX adapter: crypto.lm2:3178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3178) · [hash_sha512_cp.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha512%2Fcp%2Fhash_sha512_cp.c&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_92a09b6955b1f336).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19655)

  This function processes a single data block within the ongoing SHA-256 computation. This function is for internal use only.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19655):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha256_process(input_ctx input_data)
  ```

  **C implementation:** [sha256.c:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-632)

  Source: [sha256.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-130) · [LMX adapter: crypto.lm2:19644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19644) · [sha256.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-142) · [LMX adapter: crypto.lm2:19644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b109b89716dca82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19790)

  This function processes a single data block within the ongoing SHA-512 computation. This function is for internal use only.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19790):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha512_process(input_ctx input_data)
  ```

  **C implementation:** [sha512.c:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-748)

  Source: [sha512.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-131) · [LMX adapter: crypto.lm2:19779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19779) · [sha512.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-143) · [LMX adapter: crypto.lm2:19779](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_63412c52608a7fb8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10305)

  The SHA-224 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10305):**

  ```lm2
  crypto\mbedtls\mbedtls_sha224_self_test(input_verbose)
  ```

  **C implementation:** [sha256.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-975)

  Source: [sha256.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-175) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [sha256.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-181) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dd34d33c707ffd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L11747)

  This function calculates the SHA-224 or SHA-256 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Upstream usage excerpt:**

  ```c
   * Compute message hash
   */
  mbedtls_printf("  . Computing message hash...");
  fflush(stdout);

  if ((ret = mbedtls_sha256(message, sizeof(message), hash, 0)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_sha256 returned %d\n", ret);
      goto exit;
  }

  mbedtls_printf(" ok\n");

  dump_buf("  + Hash: ", hash, sizeof(hash));
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L11747):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256(input_input input_ilen input_output input_is224)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The SHA-256 result is calculated as
  output = SHA-256(input buffer).

  output = SHA-256( input buffer )

  </details>

  **C implementation:** [sha256.c:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-776)

  Source: [sha256.c:773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-773) · [sha256.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-145) · [LMX adapter: crypto.lm2:11732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0fcc607dc4263d4b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19699)

  This function clones the state of a SHA-256 context.

  **Call shape [`mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19699):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_clone(input_dst input_src)
  ```

  **C implementation:** [sha256.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-242)

  Source: [sha256.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-71) · [LMX adapter: crypto.lm2:19692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19692) · [sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-77) · [LMX adapter: crypto.lm2:19692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2274a9642a496a8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19715)

  This function finishes the SHA-256 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19715):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-256 final digest

  </details>

  **C implementation:** [sha256.c:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-703)

  Source: [sha256.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-700) · [sha256.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-114) · [LMX adapter: crypto.lm2:19704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d4142611c0895ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L23986)

  This function clears a SHA-256 context.

  **Call shape [`mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L23986):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_free(input_ctx)
  ```

  **C implementation:** [sha256.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-233)

  Source: [sha256.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-62) · [LMX adapter: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23980) · [sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-69) · [LMX adapter: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2fcfc72f538e5198).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L23992)

  This function initializes a SHA-256 context.

  **Call shape [`mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L23992):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_init(input_ctx)
  ```

  **C implementation:** [sha256.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-228)

  Source: [sha256.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-55) · [LMX adapter: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23980) · [sha256.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-60) · [LMX adapter: crypto.lm2:23980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9b17265614d21da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312)

  The SHA-256 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10312):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_self_test(input_verbose)
  ```

  **C implementation:** [sha256.c:968](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-968)

  Source: [sha256.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-185) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [sha256.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-191) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_671e6b335ea324ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19687)

  This function starts a SHA-224 or SHA-256 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19687):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_starts(input_ctx input_is224)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-256 context setup

  note: is224 must be defined accordingly to the enabled
  MBEDTLS_SHA224_C/MBEDTLS_SHA256_C symbols otherwise the
  function will return #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **C implementation:** [sha256.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-251)

  Source: [sha256.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-248) · [sha256.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-80) · [LMX adapter: crypto.lm2:19678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9528e6a9b53078c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19673)

  This function feeds an input buffer into an ongoing SHA-256 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19673):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-256 process buffer

  </details>

  **C implementation:** [sha256.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-648)

  Source: [sha256.c:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha256.c&lang=en#line-645) · [sha256.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha256.h&lang=en#line-97) · [LMX adapter: crypto.lm2:19660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19660)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_252c9b4fe3fc997a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10319)

  The SHA-384 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10319):**

  ```lm2
  crypto\mbedtls\mbedtls_sha384_self_test(input_verbose)
  ```

  **C implementation:** [sha512.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-1105)

  Source: [sha512.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-183) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [sha512.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-189) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19264019035f4ed4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L11766)

  This function calculates the SHA-512 or SHA-384 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L11766):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512(input_input input_ilen input_output input_is384)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The SHA-512 result is calculated as
  output = SHA-512(input buffer).

  0 for SHA-512, or `1` for SHA-384.

  output = SHA-512( input buffer )

  note: is384 must be defined accordingly with the supported
  symbols in the config file. If:
  - is384 is 0, but `MBEDTLS_SHA384_C` is not defined, or
  - is384 is 1, but `MBEDTLS_SHA512_C` is not defined
  then the function will return
  #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **C implementation:** [sha512.c:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-890)

  Source: [sha512.c:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-887) · [sha512.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-146) · [LMX adapter: crypto.lm2:11751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11751)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e82c281c56f24056).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19834)

  This function clones the state of a SHA-512 context.

  **Call shape [`mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19834):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_clone(input_dst input_src)
  ```

  **C implementation:** [sha512.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-238)

  Source: [sha512.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-72) · [LMX adapter: crypto.lm2:19827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19827) · [sha512.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-78) · [LMX adapter: crypto.lm2:19827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19827)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29a57fccb8d68573).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19850)

  This function finishes the SHA-512 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19850):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-512 final digest

  </details>

  **C implementation:** [sha512.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-817)

  Source: [sha512.c:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-814) · [sha512.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-115) · [LMX adapter: crypto.lm2:19839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e879c12e86f44bf9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L24020)

  This function clears a SHA-512 context.

  **Call shape [`mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L24020):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_free(input_ctx)
  ```

  **C implementation:** [sha512.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-229)

  Source: [sha512.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-62) · [LMX adapter: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24014) · [sha512.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-70) · [LMX adapter: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_942c99ffd8d82af5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L24026)

  This function initializes a SHA-512 context.

  **Call shape [`mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L24026):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_init(input_ctx)
  ```

  **C implementation:** [sha512.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-224)

  Source: [sha512.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-54) · [LMX adapter: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24014) · [sha512.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-60) · [LMX adapter: crypto.lm2:24014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ba318841d87ad5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333)

  The SHA-512 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_self_test(input_verbose)
  ```

  **C implementation:** [sha512.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-1098)

  Source: [sha512.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-193) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [sha512.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-199) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00a4474fdd7edfe7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19822)

  This function starts a SHA-384 or SHA-512 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19822):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_starts(input_ctx input_is384)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-512 context setup

  note: is384 must be defined accordingly to the enabled
  MBEDTLS_SHA384_C/MBEDTLS_SHA512_C symbols otherwise the
  function will return #MBEDTLS_ERR_SHA512_BAD_INPUT_DATA.

  </details>

  **C implementation:** [sha512.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-247)

  Source: [sha512.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-244) · [sha512.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-81) · [LMX adapter: crypto.lm2:19813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19813)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7df63bd0dea8397c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19808)

  This function feeds an input buffer into an ongoing SHA-512 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19808):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-512 process buffer

  </details>

  **C implementation:** [sha512.c:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-763)

  Source: [sha512.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha512.c&lang=en#line-760) · [sha512.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha512.h&lang=en#line-98) · [LMX adapter: crypto.lm2:19795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19795)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_08fcf015cbce99be).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-3 and Keccak

This family includes operations on Keccak state and result-producing functions built on it.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | State holds SHA-3; Mbed TLS id selects its size, and clone copies state from src to dst. |
| `input`, `ilen`, `in`, `inlen` | Message bytes and their length. |
| `output`, `olen`, `out` | The output buffer receives the selected hash size. Libsodium SHA3-256/512 writes 32/64 bytes; Mbed TLS takes capacity olen. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4291)

  **Call shape [`crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L4291):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
  ```

  **C implementation:** [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-153)

  Source: [crypto_hash_sha3.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-28) · [LMX adapter: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4268) · [hash_sha3.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d57bb3043ad5fbe9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7355)

  **Call shape [`crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7355):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_bytes()
  ```

  <a id="worked-capi_1170f6d3d2021fea"></a>
  **LMX example · `crypto_hash_sha3256_bytes`**

  How much space does a hexadecimal display of `crypto_hash_sha3256_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_hash_sha3256_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [hash_sha3.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-120)

  Source: [crypto_hash_sha3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1170f6d3d2021fea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3146)

  **Call shape [`crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L3146):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_final(input_state input_out)
  ```

  **C implementation:** [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-147)

  Source: [crypto_hash_sha3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-42) · [LMX adapter: crypto.lm2:3139](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3139) · [hash_sha3.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_89104bc4c8b0a7df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8488)

  **Call shape [`crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8488):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_init(input_state)
  ```

  **C implementation:** [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-132)

  Source: [crypto_hash_sha3.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-32) · [LMX adapter: crypto.lm2:8483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8483) · [hash_sha3.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_086b121892e32ee7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7360)

  **Call shape [`crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7360):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_statebytes()
  ```

  **C implementation:** [hash_sha3.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-126)

  Source: [crypto_hash_sha3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a69894b7b3632f56).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3134)

  **Call shape [`crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3134):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-140)

  Source: [crypto_hash_sha3.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-36) · [LMX adapter: crypto.lm2:3124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3124) · [hash_sha3.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30b164620f72ae91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4298)

  **Call shape [`crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L4298):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
  ```

  **C implementation:** [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-199)

  Source: [crypto_hash_sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-58) · [LMX adapter: crypto.lm2:4268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4268) · [hash_sha3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0407636f120105f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7365)

  **Call shape [`crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7365):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_bytes()
  ```

  **C implementation:** [hash_sha3.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-166)

  Source: [crypto_hash_sha3.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-55) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_22023f12c73f53f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3173)

  **Call shape [`crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L3173):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_final(input_state input_out)
  ```

  **C implementation:** [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-193)

  Source: [crypto_hash_sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-72) · [LMX adapter: crypto.lm2:3166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3166) · [hash_sha3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a0870bf61a990a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8498)

  **Call shape [`crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L8498):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_init(input_state)
  ```

  **C implementation:** [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-178)

  Source: [crypto_hash_sha3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-62) · [LMX adapter: crypto.lm2:8493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8493) · [hash_sha3.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3305ed985fa3d92e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7370)

  **Call shape [`crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7370):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_statebytes()
  ```

  **C implementation:** [hash_sha3.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-172)

  Source: [crypto_hash_sha3.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-51) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8061f4dab2a138a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3161)

  **Call shape [`crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L3161):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
  ```

  **C implementation:** [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-186)

  Source: [crypto_hash_sha3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_hash_sha3.h&lang=en#line-66) · [LMX adapter: crypto.lm2:3151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3151) · [hash_sha3.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_hash%2Fsha3%2Fhash_sha3.c&lang=en#line-186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_868943eed543030f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L12185)

  This function calculates the SHA-3 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L12185):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3(input_id input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The SHA-3 result is calculated as
  output = SHA-3(id, input buffer, d).

  output = SHA-3( input buffer )

  </details>

  **C implementation:** [sha3.c:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-379)

  Source: [sha3.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-376) · [sha3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-130) · [LMX adapter: crypto.lm2:12169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c8b59f7c02b51b1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19757)

  This function clones the state of a SHA-3 context.

  **Call shape [`mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19757):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_clone(input_dst input_src)
  ```

  **C implementation:** [sha3.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-261)

  Source: [sha3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-74) · [LMX adapter: crypto.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19750) · [sha3.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-80) · [LMX adapter: crypto.lm2:19750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_043a04733372503d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19774)

  This function finishes the SHA-3 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19774):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_finish(input_ctx input_output input_olen)
  ```

  **C implementation:** [sha3.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-342)

  Source: [sha3.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-112) · [LMX adapter: crypto.lm2:19762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19762) · [sha3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-127) · [LMX adapter: crypto.lm2:19762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19762)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_319fda030e26ba0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L24003)

  This function clears a SHA-3 context.

  **Call shape [`mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L24003):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_free(input_ctx)
  ```

  **C implementation:** [sha3.c:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-252)

  Source: [sha3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-65) · [LMX adapter: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23997) · [sha3.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-72) · [LMX adapter: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23997)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8723cc5d636245dc).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L24009)

  This function initializes a SHA-3 context.

  **Call shape [`mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L24009):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_init(input_ctx)
  ```

  **C implementation:** [sha3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-247)

  Source: [sha3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-58) · [LMX adapter: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23997) · [sha3.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-63) · [LMX adapter: crypto.lm2:23997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23997)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1cac73fbd9b2ed5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10326)

  Checkup routine for the algorithms implemented by this module: SHA3-224, SHA3-256, SHA3-384, SHA3-512.

  **Result:** 0 if successful, or 1 if the test failed.

  **Call shape [`mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10326):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_self_test(input_verbose)
  ```

  **C implementation:** [sha3.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-665)

  Source: [sha3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-159) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [sha3.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-165) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46a868fa94a5b351).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19745)

  This function starts a SHA-3 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19745):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_starts(input_ctx input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-3 context setup

  </details>

  **C implementation:** [sha3.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-270)

  Source: [sha3.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-267) · [sha3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-83) · [LMX adapter: crypto.lm2:19736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0666b050cd298d42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19731)

  This function feeds an input buffer into an ongoing SHA-3 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19731):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-3 process buffer

  </details>

  **C implementation:** [sha3.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-302)

  Source: [sha3.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha3.c&lang=en#line-299) · [sha3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha3.h&lang=en#line-95) · [LMX adapter: crypto.lm2:19720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19720)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d6cdb7ecbb4cd655).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Short keyed hashes

These functions compute a short result using a supplied key.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `inlen` | Input message bytes and their count. |
| `k` | A 16-byte SipHash key; keygen fills it with a new value. |
| `out` | SipHash-2-4 writes 8 bytes and SipHash-x-2-4 writes 16. Bytes/keybytes queries return the selected family’s sizes. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4402)

  **Call shape [`crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L4402):**

  ```lm2
  crypto\libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [crypto_shorthash.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=en#line-24)

  Source: [crypto_shorthash.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=en#line-29) · [LMX adapter: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1382e5ff597851f8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8107)

  **Call shape [`crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8107):**

  ```lm2
  crypto\libsodium\crypto_shorthash_bytes()
  ```

  **C implementation:** [crypto_shorthash.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=en#line-6)

  Source: [crypto_shorthash.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_adbf3548fef99c63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8112)

  **Call shape [`crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8112):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keybytes()
  ```

  **C implementation:** [crypto_shorthash.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=en#line-12)

  Source: [crypto_shorthash.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_401e4b237c1345b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8938)

  **Call shape [`crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8938):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keygen(input_k)
  ```

  **C implementation:** [crypto_shorthash.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=en#line-31)

  Source: [crypto_shorthash.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=en#line-34) · [LMX adapter: crypto.lm2:8934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8934)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_94ae35f17f5baa62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6703)

  **Call shape [`crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6703):**

  ```lm2
  crypto\libsodium\crypto_shorthash_primitive()
  ```

  **C implementation:** [crypto_shorthash.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fcrypto_shorthash.c&lang=en#line-18)

  Source: [crypto_shorthash.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_183f7e2526bf8917).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4410)

  **Call shape [`crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L4410):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [shorthash_siphash24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphash24_ref.c&lang=en#line-6)

  Source: [crypto_shorthash_siphash24.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-25) · [LMX adapter: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bb7ee347a69aeee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8118)

  -- 64-bit output --

  **Call shape [`crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8118):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_bytes()
  ```

  <a id="worked-capi_22acf1124dc20a15"></a>
  **LMX example · `crypto_shorthash_siphash24_bytes`**

  How much space does a hexadecimal display of `crypto_shorthash_siphash24_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_shorthash_siphash24_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [shorthash_siphash24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=en#line-4)

  Source: [crypto_shorthash_siphash24.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-14) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754) · [crypto_shorthash_siphash24.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-18) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_22acf1124dc20a15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8123)

  **Call shape [`crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8123):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_keybytes()
  ```

  **C implementation:** [shorthash_siphash24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphash24.c&lang=en#line-9)

  Source: [crypto_shorthash_siphash24.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-22) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed5a34d677bc745e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4418)

  **Call shape [`crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L4418):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
  ```

  **C implementation:** [shorthash_siphashx24_ref.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fref%2Fshorthash_siphashx24_ref.c&lang=en#line-6)

  Source: [crypto_shorthash_siphash24.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4333)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b01501328ec63eb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8129)

  -- 128-bit output --

  **Call shape [`crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8129):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_bytes()
  ```

  **C implementation:** [shorthash_siphashx24.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=en#line-4)

  Source: [crypto_shorthash_siphash24.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754) · [crypto_shorthash_siphash24.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61db3ef0fcc848b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8134)

  **Call shape [`crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8134):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
  ```

  **C implementation:** [shorthash_siphashx24.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_shorthash%2Fsiphash24%2Fshorthash_siphashx24.c&lang=en#line-9)

  Source: [crypto_shorthash_siphash24.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_shorthash_siphash24.h&lang=en#line-38) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ab59f782e415a476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### SHAKE and extendable output

The caller specifies the output length for functions supporting extendable output.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `domain` | State holds SHAKE/TurboSHAKE; init_with_domain selects a domain-separation byte for the computation. |
| `in`, `inlen` | Update adds inlen input bytes before switching to squeeze. |
| `out`, `outlen` | Squeeze writes outlen bytes; later squeeze calls continue the same output stream. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5805)

  **Call shape [`crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L5805):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
  ```

  **C implementation:** [xof_shake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-24)

  Source: [crypto_xof_shake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-32) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93a836c5988702f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336)

  **Call shape [`crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_blockbytes()
  ```

  <a id="worked-capi_e644f993f2530e0d"></a>
  **LMX example · `crypto_xof_shake128_blockbytes`**

  Compare the result of `crypto_xof_shake128_blockbytes` with a threshold of 16, including the boundary.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_xof_shake128_blockbytes()
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  **C implementation:** [xof_shake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-6)

  Source: [crypto_xof_shake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e644f993f2530e0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8399)

  **Call shape [`crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8399):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_domain_standard()
  ```

  **C implementation:** [xof_shake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-18)

  Source: [crypto_xof_shake128.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-25) · [LMX adapter: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_79ea91219824f03f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8547)

  **Call shape [`crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8547):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init(input_state)
  ```

  **C implementation:** [xof_shake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-33)

  Source: [crypto_xof_shake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-36) · [LMX adapter: crypto.lm2:8542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8542)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa465ecf37413e94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3572)

  **Call shape [`crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3572):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
  ```

  **C implementation:** [xof_shake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-43)

  Source: [crypto_xof_shake128.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-39) · [LMX adapter: crypto.lm2:3565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_57982193ec5716dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3560)

  **Call shape [`crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3560):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
  ```

  **C implementation:** [xof_shake128.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-63)

  Source: [crypto_xof_shake128.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-48) · [LMX adapter: crypto.lm2:3551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5ff996e491230b8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341)

  **Call shape [`crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_statebytes()
  ```

  **C implementation:** [xof_shake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-12)

  Source: [crypto_xof_shake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56c9e7bf4e8f431d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3546)

  **Call shape [`crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3546):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
  ```

  **C implementation:** [xof_shake128.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake128%2Fxof_shake128.c&lang=en#line-53)

  Source: [crypto_xof_shake128.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake128.h&lang=en#line-43) · [LMX adapter: crypto.lm2:3537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b66edf1330c0f2f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5814)

  One-shot API

  **Call shape [`crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L5814):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
  ```

  **C implementation:** [xof_shake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-24)

  Source: [crypto_xof_shake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-27) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794) · [crypto_xof_shake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-29) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3783f8d2f82e4bd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346)

  **Call shape [`crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8346):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_blockbytes()
  ```

  **C implementation:** [xof_shake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-6)

  Source: [crypto_xof_shake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2e97c50700611d79).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8404)

  **Call shape [`crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8404):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_domain_standard()
  ```

  **C implementation:** [xof_shake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-18)

  Source: [crypto_xof_shake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-21) · [LMX adapter: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a259f870aec4a94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8558)

  Streaming API with standard domain

  **Call shape [`crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8558):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init(input_state)
  ```

  **C implementation:** [xof_shake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-33)

  Source: [crypto_xof_shake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-32) · [LMX adapter: crypto.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8552) · [crypto_xof_shake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-34) · [LMX adapter: crypto.lm2:8552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8552)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8264828249d86d9f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3613)

  Streaming API with custom domain

  **Call shape [`crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3613):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
  ```

  **C implementation:** [xof_shake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-43)

  Source: [crypto_xof_shake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-36) · [LMX adapter: crypto.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3605) · [crypto_xof_shake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-38) · [LMX adapter: crypto.lm2:3605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5d959876c1caa51).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3600)

  **Call shape [`crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3600):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
  ```

  **C implementation:** [xof_shake256.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-63)

  Source: [crypto_xof_shake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-47) · [LMX adapter: crypto.lm2:3591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30de41b83d1de438).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351)

  **Call shape [`crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_statebytes()
  ```

  **C implementation:** [xof_shake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-12)

  Source: [crypto_xof_shake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6ecc471b820c0130).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3586)

  **Call shape [`crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3586):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [xof_shake256.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fshake256%2Fxof_shake256.c&lang=en#line-53)

  Source: [crypto_xof_shake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_shake256.h&lang=en#line-42) · [LMX adapter: crypto.lm2:3577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3577)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21a66c96a811a4b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5823)

  One-shot API

  **Call shape [`crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L5823):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
  ```

  **C implementation:** [xof_turboshake128.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-24)

  Source: [crypto_xof_turboshake128.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-27) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794) · [crypto_xof_turboshake128.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-29) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e908d5477c3661cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356)

  **Call shape [`crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8356):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_blockbytes()
  ```

  **C implementation:** [xof_turboshake128.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-6)

  Source: [crypto_xof_turboshake128.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f41998f4f8ab1c89).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8409)

  **Call shape [`crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8409):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_domain_standard()
  ```

  **C implementation:** [xof_turboshake128.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-18)

  Source: [crypto_xof_turboshake128.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-21) · [LMX adapter: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4f3184d46e464c7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8569)

  Streaming API with standard domain

  **Call shape [`crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8569):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init(input_state)
  ```

  **C implementation:** [xof_turboshake128.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-33)

  Source: [crypto_xof_turboshake128.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-32) · [LMX adapter: crypto.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8563) · [crypto_xof_turboshake128.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-34) · [LMX adapter: crypto.lm2:8563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_326fdb0e88f76312).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3654)

  Streaming API with custom domain

  **Call shape [`crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3654):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
  ```

  **C implementation:** [xof_turboshake128.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-43)

  Source: [crypto_xof_turboshake128.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-36) · [LMX adapter: crypto.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3646) · [crypto_xof_turboshake128.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-38) · [LMX adapter: crypto.lm2:3646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3646)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8d21f64eb02fb234).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3641)

  **Call shape [`crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3641):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
  ```

  **C implementation:** [xof_turboshake128.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-64)

  Source: [crypto_xof_turboshake128.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-47) · [LMX adapter: crypto.lm2:3632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d273fac014618487).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361)

  **Call shape [`crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8361):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_statebytes()
  ```

  **C implementation:** [xof_turboshake128.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-12)

  Source: [crypto_xof_turboshake128.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a60dc5e9a26c7a50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3627)

  **Call shape [`crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L3627):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
  ```

  **C implementation:** [xof_turboshake128.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake128%2Fxof_turboshake128.c&lang=en#line-54)

  Source: [crypto_xof_turboshake128.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake128.h&lang=en#line-42) · [LMX adapter: crypto.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3618)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7507491dfbbd387e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5832)

  One-shot API

  **Call shape [`crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L5832):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
  ```

  **C implementation:** [xof_turboshake256.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-24)

  Source: [crypto_xof_turboshake256.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-27) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794) · [crypto_xof_turboshake256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-29) · [LMX adapter: crypto.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5794)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38fe4972efe96d07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366)

  **Call shape [`crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8366):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_blockbytes()
  ```

  **C implementation:** [xof_turboshake256.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-6)

  Source: [crypto_xof_turboshake256.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b0ddad6d96311bc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8414)

  **Call shape [`crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L8414):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_domain_standard()
  ```

  **C implementation:** [xof_turboshake256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-18)

  Source: [crypto_xof_turboshake256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-21) · [LMX adapter: crypto.lm2:8374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bd0eb82f2ac1d396).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8580)

  Streaming API with standard domain

  **Call shape [`crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8580):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init(input_state)
  ```

  **C implementation:** [xof_turboshake256.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-33)

  Source: [crypto_xof_turboshake256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-32) · [LMX adapter: crypto.lm2:8574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8574) · [crypto_xof_turboshake256.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-34) · [LMX adapter: crypto.lm2:8574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8574)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6fcaf065b23f19f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3695)

  Streaming API with custom domain

  **Call shape [`crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L3695):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
  ```

  **C implementation:** [xof_turboshake256.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-43)

  Source: [crypto_xof_turboshake256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-36) · [LMX adapter: crypto.lm2:3687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3687) · [crypto_xof_turboshake256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-38) · [LMX adapter: crypto.lm2:3687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3687)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_51dde345cd220eb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3682)

  **Call shape [`crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L3682):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
  ```

  **C implementation:** [xof_turboshake256.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-64)

  Source: [crypto_xof_turboshake256.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-47) · [LMX adapter: crypto.lm2:3673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3673)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_848f1f02a905bfeb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371)

  **Call shape [`crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8371):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_statebytes()
  ```

  **C implementation:** [xof_turboshake256.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-12)

  Source: [crypto_xof_turboshake256.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_507d295a6f5a4429).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3668)

  **Call shape [`crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L3668):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
  ```

  **C implementation:** [xof_turboshake256.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_xof%2Fturboshake256%2Fxof_turboshake256.c&lang=en#line-54)

  Source: [crypto_xof_turboshake256.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_xof_turboshake256.h&lang=en#line-42) · [LMX adapter: crypto.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3659)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91153fc25fc102bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### MD2, MD4 and MD5

Each algorithm has its own state, chunk processing and final result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 16-byte MD5 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17859)

  MD5 process data block (internal use only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17859):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_md5_process(input_ctx input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-64)

  Source: [md5.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-136) · [LMX adapter: crypto.lm2:17850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17850) · [md5.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-149) · [LMX adapter: crypto.lm2:17850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6079a66a6ea08f46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L11782)

  Output = MD5( input buffer )

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L11782):**

  ```lm2
  crypto\mbedtls\mbedtls_md5(input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  output = MD5( input buffer )

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-317)

  Source: [md5.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-314) · [md5.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-152) · [LMX adapter: crypto.lm2:11771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_efb58874df2e76df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17887)

  Clone (the state of) an MD5 context

  **Call shape [`mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17887):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_clone(input_dst input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-41)

  Source: [md5.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-74) · [LMX adapter: crypto.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17880) · [md5.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-85) · [LMX adapter: crypto.lm2:17880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_96ea8b7e6cea2255).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17901)

  MD5 final digest

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17901):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-255)

  Source: [md5.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-120) · [LMX adapter: crypto.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17892) · [md5.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-133) · [LMX adapter: crypto.lm2:17892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17892)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b0f459c60e80d0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L23688)

  Clear MD5 context

  **Call shape [`mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L23688):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-32)

  Source: [md5.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-62) · [LMX adapter: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23683) · [md5.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-72) · [LMX adapter: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_872e82c1c56e0736).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L23694)

  Initialize MD5 context

  **Call shape [`mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L23694):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The MD5 algorithm was designed by Ron Rivest in 1991.

  http://www.ietf.org/rfc/rfc1321.txt

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-27)

  Source: [md5.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-7) · [md5.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-50) · [LMX adapter: crypto.lm2:23683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f220489cb0b085a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10242):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_self_test(input_verbose)
  ```

  <a id="worked-capi_dc4c752f7b206c5b"></a>
  **LMX example · `mbedtls_md5_self_test`**

  Run the MD5 self-test quietly.

  ```lm2
  int: verbose := 0
  int: status := crypto\mbedtls\mbedtls_md5_self_test(verbose)
  int: passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-385)

  Source: [md5.c:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-382) · [md5.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-172) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc4c752f7b206c5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23679)

  MD5 context setup

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23679):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_starts(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-50)

  Source: [md5.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-88) · [LMX adapter: crypto.lm2:23672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23672) · [md5.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-100) · [LMX adapter: crypto.lm2:23672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23672)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4d735a695f10ed0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17875)

  MD5 process buffer

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17875):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: MD5 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [md5.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fmd5.c&lang=en#line-203)

  Source: [md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-102) · [LMX adapter: crypto.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17864) · [md5.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fmd5.h&lang=en#line-116) · [LMX adapter: crypto.lm2:17864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6189ff8a94e6782).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### SHA-1

One-shot and streaming forms produce the result of the same selected algorithm.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 20-byte SHA-1 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L19595)

  SHA-1 process data block (internal use only).

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L19595):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha1_process(input_ctx input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-65)

  Source: [sha1.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-153) · [LMX adapter: crypto.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19585) · [sha1.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-168) · [LMX adapter: crypto.lm2:19585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19585)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7a49e2983da107b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L11808)

  This function calculates the SHA-1 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L11808):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1(input_input input_ilen input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The function allocates the context, performs the
  calculation, and frees the context.

  The SHA-1 result is calculated as
  output = SHA-1(input buffer).

  output = SHA-1( input buffer )

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-354)

  Source: [sha1.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-351) · [sha1.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-171) · [LMX adapter: crypto.lm2:11787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11787)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6397ebecfa78b385).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19624)

  This function clones the state of a SHA-1 context.

  **Call shape [`mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19624):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_clone(input_dst input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-41)

  Source: [sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-84) · [LMX adapter: crypto.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19617) · [sha1.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-95) · [LMX adapter: crypto.lm2:19617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a989ca8767eb8772).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19639)

  This function finishes the SHA-1 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19639):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_finish(input_ctx input_output)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-1 final digest

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-291)

  Source: [sha1.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-288) · [sha1.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-134) · [LMX adapter: crypto.lm2:19629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_522831cbcb0b2f6d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L23969)

  This function clears a SHA-1 context.

  **Call shape [`mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L23969):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-32)

  Source: [sha1.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-69) · [LMX adapter: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23963) · [sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-82) · [LMX adapter: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23963)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8eb3406876532b8b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L23975)

  This function initializes a SHA-1 context.

  **Call shape [`mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L23975):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The SHA-1 standard was published by NIST in 1993.

  http://www.itl.nist.gov/fipspubs/fip180-1.htm

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-27)

  Source: [sha1.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-7) · [sha1.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-56) · [LMX adapter: crypto.lm2:23963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23963)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_551bf28c8ae056f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298)

  The SHA-1 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_self_test(input_verbose)
  ```

  <a id="worked-capi_bbefdb203fce0d67"></a>
  **LMX example · `mbedtls_sha1_self_test`**

  Run the SHA1 self-test quietly.

  ```lm2
  int: verbose := 0
  int: status := crypto\mbedtls\mbedtls_sha1_self_test(verbose)
  int: passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-409)

  Source: [sha1.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-406) · [sha1.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-200) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bbefdb203fce0d67).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23959)

  This function starts a SHA-1 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L23959):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_starts(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-1 context setup

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-50)

  Source: [sha1.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-47) · [sha1.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-98) · [LMX adapter: crypto.lm2:23952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23952)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_319b4dd7342d3601).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L19612)

  This function feeds an input buffer into an ongoing SHA-1 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L19612):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_update(input_ctx input_input input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SHA-1 process buffer

  warning: SHA-1 is considered a weak message digest and its use
  constitutes a security risk. We recommend considering
  stronger message digests instead.

  </details>

  **C implementation:** [sha1.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-238)

  Source: [sha1.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fsha1.c&lang=en#line-235) · [sha1.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fsha1.h&lang=en#line-113) · [LMX adapter: crypto.lm2:19600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b7eb1f9c9f214f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-1](https://en.wikipedia.org/wiki/SHA-1) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Keccak permutation

Operations initialize state, apply the permutation, and read or change its bytes.

| Arguments | Purpose and use |
| --- | --- |
| `state` | Keccak-f[1600] state contains 25 64-bit words; permutation updates it in place. |
| `bytes`, `offset`, `length` | Inject XORs input bytes into state, and extract reads bytes from it. Offset and length select a byte span in the state. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2827)

  **Call shape [`crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2827):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
  ```

  **C implementation:** [keccak1600.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-40)

  Source: [crypto_core_keccak1600.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-49) · [LMX adapter: crypto.lm2:2817](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2817)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fd746443603983d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8458)

  **Call shape [`crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L8458):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_init(input_state)
  ```

  **C implementation:** [keccak1600.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-26)

  Source: [crypto_core_keccak1600.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-39) · [LMX adapter: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_807fd9887812d7b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8463)

  **Call shape [`crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L8463):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_12(input_state)
  ```

  **C implementation:** [keccak1600.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-54)

  Source: [crypto_core_keccak1600.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-59) · [LMX adapter: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_77de5e3beb292894).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8468)

  **Call shape [`crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L8468):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_24(input_state)
  ```

  **C implementation:** [keccak1600.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-48)

  Source: [crypto_core_keccak1600.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-55) · [LMX adapter: crypto.lm2:8454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d2fba2af27313a62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Call shape [`crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_statebytes()
  ```

  <a id="worked-capi_6146eb8bcf25c1c2"></a>
  **LMX example · `crypto_core_keccak1600_statebytes`**

  How much space does a hexadecimal display of `crypto_core_keccak1600_statebytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_core_keccak1600_statebytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [keccak1600.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-20)

  Source: [crypto_core_keccak1600.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6146eb8bcf25c1c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2985)

  **Call shape [`crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2985):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
  ```

  **C implementation:** [keccak1600.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fkeccak1600%2Fkeccak1600.c&lang=en#line-32)

  Source: [crypto_core_keccak1600.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_keccak1600.h&lang=en#line-43) · [LMX adapter: crypto.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f97ea33bfc7bf0d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
