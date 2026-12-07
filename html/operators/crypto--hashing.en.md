# Cryptographic hashes

Cryptographic hashes — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A hash maps an arbitrary-length message to a result of a defined size. A one-shot operation accepts the entire input; a streaming operation uses state and successive chunks. Output size and keyed operation depend on the selected family.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Encryption, hashing, key exchange and digital signatures. |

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

- [`crypto\crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L24184)

  **Call shape [`crypto_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L24184):**

  ```lm2
  crypto\monocypher\crypto_blake2b(input_hash input_hash_size input_message input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:126](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_5e60129d361b6c2e).

- [`crypto\crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L23878)

  **Call shape [`crypto_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L23878):**

  ```lm2
  crypto\monocypher\crypto_blake2b_final(input_ctx input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:149](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_c2e3c77fe7175bf2).

- [`crypto\crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L23889)

  **Call shape [`crypto_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L23889):**

  ```lm2
  crypto\monocypher\crypto_blake2b_init(input_ctx input_hash_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:144](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_de7d476f373255e6).

- [`crypto\crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L24203)

  **Call shape [`crypto_blake2b_keyed`](../../docs/core_catalog/bindings/crypto.lm2#L24203):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed(input_hash input_hash_size input_key input_key_size input_message input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8951e2d212bfaa25).

- [`crypto\crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L23904)

  **Call shape [`crypto_blake2b_keyed_init`](../../docs/core_catalog/bindings/crypto.lm2#L23904):**

  ```lm2
  crypto\monocypher\crypto_blake2b_keyed_init(input_ctx input_hash_size input_key input_key_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:145](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e88c50881d8249e9).

- [`crypto\crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L23867)

  **Call shape [`crypto_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L23867):**

  ```lm2
  crypto\monocypher\crypto_blake2b_update(input_ctx input_message input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:147](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4e926c77875958ce).

- [`crypto\crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L4494)

  **Call shape [`crypto_generichash`](../../docs/core_catalog/bindings/crypto.lm2#L4494):**

  ```lm2
  crypto\libsodium\crypto_generichash(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c8a6c632c84db84a).

- [`crypto\crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L4504)

  **Call shape [`crypto_generichash_blake2b`](../../docs/core_catalog/bindings/crypto.lm2#L4504):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b(input_out input_outlen input_in input_inlen input_key input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d806aa9ec556a34b).

- [`crypto\crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6735)

  **Call shape [`crypto_generichash_blake2b_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6735):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_72b3843556087515).

- [`crypto\crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6740)

  **Call shape [`crypto_generichash_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6740):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f9e82d6aa8a7d7f).

- [`crypto\crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6745)

  **Call shape [`crypto_generichash_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6745):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e6b416c7ee16636b).

- [`crypto\crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L5311)

  **Call shape [`crypto_generichash_blake2b_final`](../../docs/core_catalog/bindings/crypto.lm2#L5311):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_final(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3f4abf1f7e8a0eb3).

- [`crypto\crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L5297)

  **Call shape [`crypto_generichash_blake2b_init`](../../docs/core_catalog/bindings/crypto.lm2#L5297):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init(input_state input_key input_keylen input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48d556df15562733).

- [`crypto\crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5281)

  **Call shape [`crypto_generichash_blake2b_init_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L5281):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_init_salt_personal(input_state input_key input_keylen input_outlen input_salt input_personal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_09290d29072afe9d).

- [`crypto\crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6750)

  **Call shape [`crypto_generichash_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6750):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_37e756dafb32657b).

- [`crypto\crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6755)

  **Call shape [`crypto_generichash_blake2b_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6755):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9615c21f0ae27bdd).

- [`crypto\crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6760)

  **Call shape [`crypto_generichash_blake2b_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6760):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keybytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5cf782cf8c7c8182).

- [`crypto\crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1983)

  **Call shape [`crypto_generichash_blake2b_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1983):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2df59edb54659bf3).

- [`crypto\crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6765)

  **Call shape [`crypto_generichash_blake2b_personalbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6765):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_personalbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bde5f69321a76126).

- [`crypto\crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L4474)

  **Call shape [`crypto_generichash_blake2b_salt_personal`](../../docs/core_catalog/bindings/crypto.lm2#L4474):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_salt_personal(input_out input_outlen input_in input_inlen input_key input_keylen input_salt input_personal)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4063df9357bae65c).

- [`crypto\crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6770)

  **Call shape [`crypto_generichash_blake2b_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6770):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_saltbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cdcf74da9d8e831e).

- [`crypto\crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6775)

  **Call shape [`crypto_generichash_blake2b_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6775):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash_blake2b.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e71cf5c8a43e194).

- [`crypto\crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L5261)

  **Call shape [`crypto_generichash_blake2b_update`](../../docs/core_catalog/bindings/crypto.lm2#L5261):**

  ```lm2
  crypto\libsodium\crypto_generichash_blake2b_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash_blake2b.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash_blake2b.h#L104)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54f52e316d308e19).

- [`crypto\crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6780)

  **Call shape [`crypto_generichash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6780):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_28e5aa1bee01d7ed).

- [`crypto\crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6785)

  **Call shape [`crypto_generichash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6785):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2a17499bfce61233).

- [`crypto\crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6790)

  **Call shape [`crypto_generichash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6790):**

  ```lm2
  crypto\libsodium\crypto_generichash_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63f80d14249275be).

- [`crypto\crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L5355)

  **Call shape [`crypto_generichash_final`](../../docs/core_catalog/bindings/crypto.lm2#L5355):**

  ```lm2
  crypto\libsodium\crypto_generichash_final(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55211ebc650d742e).

- [`crypto\crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L5341)

  **Call shape [`crypto_generichash_init`](../../docs/core_catalog/bindings/crypto.lm2#L5341):**

  ```lm2
  crypto\libsodium\crypto_generichash_init(input_state input_key input_keylen input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ae3b449211c373f6).

- [`crypto\crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6795)

  **Call shape [`crypto_generichash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6795):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a6440a958585e948).

- [`crypto\crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6800)

  **Call shape [`crypto_generichash_keybytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6800):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98b5e18c9b1476f2).

- [`crypto\crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6805)

  **Call shape [`crypto_generichash_keybytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6805):**

  ```lm2
  crypto\libsodium\crypto_generichash_keybytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5aa1648340c067c).

- [`crypto\crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1974)

  **Call shape [`crypto_generichash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1974):**

  ```lm2
  crypto\libsodium\crypto_generichash_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_de3b10edf5ccb5fc).

- [`crypto\crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6070)

  **Call shape [`crypto_generichash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6070):**

  ```lm2
  crypto\libsodium\crypto_generichash_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b43a6c244ba6260).

- [`crypto\crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6810)

  **Call shape [`crypto_generichash_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6810):**

  ```lm2
  crypto\libsodium\crypto_generichash_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_generichash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f36cc9305a2e29d3).

- [`crypto\crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L5325)

  **Call shape [`crypto_generichash_update`](../../docs/core_catalog/bindings/crypto.lm2#L5325):**

  ```lm2
  crypto\libsodium\crypto_generichash_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_generichash.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_generichash.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a56ccc7ef5044c09).

### Hash contexts and hash verification

Shared operations select an algorithm, accumulate input and obtain or compare the result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `operation`, `src`, `dst`, `source_operation`, `target_operation` | Hash state retains a computation between update and finish; clone takes separate source and destination. |
| `md_info`, `md_type`, `md_name`, `psa_alg`, `hash_alg`, `alg`, `hmac` | An identifier or descriptor selects the hash; Mbed TLS setup uses hmac to prepare HMAC support in the context. |
| `in`, `inlen`, `input`, `ilen`, `input_length`, `data`, `path` | Input is bytes with a length or a file path. RIPEMD-160 internal_process takes one full block. |
| `out`, `output`, `hash`, `hash_size`, `hash_length` | Compute/finish writes a hash into a buffer of explicit capacity; compare/verify reads the expected hash. Hash_length reports the length or supplies it in verify form. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L2872)

  **Call shape [`crypto_hash`](../../docs/core_catalog/bindings/crypto.lm2#L2872):**

  ```lm2
  crypto\libsodium\crypto_hash(input_out input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L28) · [crypto_hash.c:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/crypto_hash.c#L11)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5d8e52e8566b5e2b).

- [`crypto\crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6815)

  **Call shape [`crypto_hash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6815):**

  ```lm2
  crypto\libsodium\crypto_hash_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00579edfd8132c1d).

- [`crypto\crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6075)

  **Call shape [`crypto_hash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6075):**

  ```lm2
  crypto\libsodium\crypto_hash_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d349983683efb6ca).

- [`crypto\mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L18438)

  RIPEMD-160 process data block (internal use only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_internal_ripemd160_process`](../../docs/core_catalog/bindings/crypto.lm2#L18438):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_ripemd160_process(input_ctx input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.c:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L66) · [ripemd160.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_505a6f56bf5019c7).

- [`crypto\mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L11103)

  This function calculates the message-digest of a buffer, with respect to a configurable message-digest algorithm in a single call.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md`](../../docs/core_catalog/bindings/crypto.lm2#L11103):**

  ```lm2
  crypto\mbedtls\mbedtls_md(input_md_info input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L318) · [md.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L337)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c3918559f4ddfa8f).

- [`crypto\mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17285)

  This function clones the state of a message-digest context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification failure.
  #MBEDTLS_ERR_MD_FEATURE_UNAVAILABLE if both contexts are
  not using the same engine. This can be avoided by moving
  the call to psa_crypto_init() before the first call to
  mbedtls_md_setup().

  **Call shape [`mbedtls_md_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17285):**

  ```lm2
  crypto\mbedtls\mbedtls_md_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L199) · [md.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e900febdba2aac9).

- [`crypto\mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L11120)

  This function calculates the message-digest checksum result of the contents of the provided file.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_FILE_IO_ERROR on an I/O error accessing
  the file pointed by `path.`
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` was NULL.

  **Call shape [`mbedtls_md_file`](../../docs/core_catalog/bindings/crypto.lm2#L11120):**

  ```lm2
  crypto\mbedtls\mbedtls_md_file(input_md_info input_path input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L389) · [md.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L407)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_019bd87bfba84611).

- [`crypto\mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17365)

  This function finishes the digest operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17365):**

  ```lm2
  crypto\mbedtls\mbedtls_md_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L297) · [md.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2421f501f242ae0e).

- [`crypto\mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L21412)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_free`](../../docs/core_catalog/bindings/crypto.lm2#L21412):**

  ```lm2
  crypto\mbedtls\mbedtls_md_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L161) · [md.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_934cceda0091a734).

- [`crypto\mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9394)

  This function returns the name of the message digest for the message-digest information structure given.

  **Result:** The name of the message digest.

  **Call shape [`mbedtls_md_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L9394):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_name(input_md_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L364) · [md.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b0e70bda7841c6c).

- [`crypto\mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L9405)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_get_size`](../../docs/core_catalog/bindings/crypto.lm2#L9405):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size(input_md_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L226) · [md.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4febc6afb8366bc4).

- [`crypto\mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9908)

  This function gives the message-digest size associated to message-digest type.

  **Result:** The size of the message-digest output in Bytes,
  or 0 if the message-digest type is not known.

  **Call shape [`mbedtls_md_get_size_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9908):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_size_from_type(input_md_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L237) · [md.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3526697e9aa236d2).

- [`crypto\mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9416)

  This function extracts the message-digest type from the message-digest information structure.

  **Result:** The type of the message digest.

  **Call shape [`mbedtls_md_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L9416):**

  ```lm2
  crypto\mbedtls\mbedtls_md_get_type(input_md_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L251) · [md.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f53116bade0c7f97).

- [`crypto\mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L9382)

  This function returns the message-digest information from the given context.

  **Result:** The message-digest information associated with `ctx.`
  `NULL` if `ctx` is `NULL.`

  **Call shape [`mbedtls_md_info_from_ctx`](../../docs/core_catalog/bindings/crypto.lm2#L9382):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_ctx(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L375) · [md.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8d94da08f2801f0).

- [`crypto\mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9108)

  This function returns the message-digest information associated with the given digest name.

  **Result:** The message-digest information associated with `md_name.`
  NULL if the associated message-digest information is not found.

  **Call shape [`mbedtls_md_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L9108):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_string(input_md_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L353) · [md.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L362)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7c435961b900b46).

- [`crypto\mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9897)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9897):**

  ```lm2
  crypto\mbedtls\mbedtls_md_info_from_type(input_md_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L140) · [md.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0075fb115fb5cc43).

- [`crypto\mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L21418)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_init`](../../docs/core_catalog/bindings/crypto.lm2#L21418):**

  ```lm2
  crypto\mbedtls\mbedtls_md_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L151) · [md.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_636b128c08ddfed9).

- [`crypto\mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20619)

  This function returns the list of digests supported by the generic digest module.

  **Result:** A statically allocated array of digests. Each element
  in the returned list is an integer belonging to the
  message-digest enumeration #mbedtls_md_type_t.
  The last entry is 0.

  **Call shape [`mbedtls_md_list`](../../docs/core_catalog/bindings/crypto.lm2#L20619):**

  ```lm2
  crypto\mbedtls\mbedtls_md_list()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [md.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L340) · [md.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d052f623c320b3f).

- [`crypto\mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9919)

  This function returns the PSA algorithm identifier associated with the given digest type.

  **Result:** The PSA algorithm identifier associated with `md_type`,
  regardless of whether it is supported or not.

  **Call shape [`mbedtls_md_psa_alg_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L9919):**

  ```lm2
  crypto\mbedtls\mbedtls_md_psa_alg_from_type(input_md_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_util.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L106) · [psa_util.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5439f7bf1522f2cd).

- [`crypto\mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17269)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_md_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17269):**

  ```lm2
  crypto\mbedtls\mbedtls_md_setup(input_ctx input_md_info input_hmac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L177) · [md.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a5ed46942b97c49).

- [`crypto\mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21402)

  This function starts a message-digest computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21402):**

  ```lm2
  crypto\mbedtls\mbedtls_md_starts(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L262) · [md.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00245f351c88900d).

- [`crypto\mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10010)

  This function returns the given digest type associated with the PSA algorithm identifier.

  **Result:** The MD type associated with `psa_alg`,
  regardless of whether it is supported or not.

  **Call shape [`mbedtls_md_type_from_psa_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10010):**

  ```lm2
  crypto\mbedtls\mbedtls_md_type_from_psa_alg(input_psa_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_util.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L126) · [psa_util.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f76792e9abcce007).

- [`crypto\mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17310)

  This function feeds an input buffer into an ongoing message-digest computation.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Call shape [`mbedtls_md_update`](../../docs/core_catalog/bindings/crypto.lm2#L17310):**

  ```lm2
  crypto\mbedtls\mbedtls_md_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L278) · [md.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f1433d950cf3449).

- [`crypto\mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L12016)

  Output = RIPEMD-160( input buffer )

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160`](../../docs/core_catalog/bindings/crypto.lm2#L12016):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160(input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.c:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L370) · [ripemd160.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d092b325eaa8d1b).

- [`crypto\mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18408)

  Clone (the state of) a RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18408):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L55) · [ripemd160.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9a20283a3565c8d).

- [`crypto\mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18452)

  RIPEMD-160 final digest

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18452):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L86) · [ripemd160.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee0abe73fa8af672).

- [`crypto\mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L21599)

  Clear RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_free`](../../docs/core_catalog/bindings/crypto.lm2#L21599):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L48) · [ripemd160.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_87b47935e48c4321).

- [`crypto\mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L21605)

  Initialize RIPEMD-160 context

  **Call shape [`mbedtls_ripemd160_init`](../../docs/core_catalog/bindings/crypto.lm2#L21605):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L8) · [ripemd160.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2f953e9a54d93e1).

- [`crypto\mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10245)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_ripemd160_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10245):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ripemd160.c#L443) · [ripemd160.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_58d28472cbd6864e).

- [`crypto\mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21590)

  RIPEMD-160 context setup

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21590):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_starts(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L64) · [ripemd160.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1c1ba001f42cc30f).

- [`crypto\mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L18424)

  RIPEMD-160 process buffer

  **Result:** 0 if successful

  **Call shape [`mbedtls_ripemd160_update`](../../docs/core_catalog/bindings/crypto.lm2#L18424):**

  ```lm2
  crypto\mbedtls\mbedtls_ripemd160_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ripemd160.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L73) · [ripemd160.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ripemd160.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0149aca2a0c79e4d).

- [`crypto\psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L9999)

  Check if PSA is capable of handling the specified hash algorithm.

  **Result:** 1 if the PSA can handle `hash_alg`, 0 otherwise.

  **Call shape [`psa_can_do_hash`](../../docs/core_catalog/bindings/crypto.lm2#L9999):**

  ```lm2
  crypto\mbedtls\psa_can_do_hash(input_hash_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_extra.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L766) · [crypto_extra.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L780)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc6d82ccbdc14de7).

- [`crypto\psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21757)

  Abort a hash operation.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21757):**

  ```lm2
  crypto\mbedtls\psa_hash_abort(input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1121) · [crypto.h:1146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9702a6908145c2a5).

- [`crypto\psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L11631)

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

  **Call shape [`psa_hash_clone`](../../docs/core_catalog/bindings/crypto.lm2#L11631):**

  ```lm2
  crypto\mbedtls\psa_hash_clone(input_source_operation input_target_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1148) · [crypto.h:1175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8e3aed226ba5b25).

- [`crypto\psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L13697)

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

  **Call shape [`psa_hash_compare`](../../docs/core_catalog/bindings/crypto.lm2#L13697):**

  ```lm2
  crypto\mbedtls\psa_hash_compare(input_alg input_input input_input_length input_hash input_hash_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L882) · [crypto.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee3e5344a7eb90cc).

- [`crypto\psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13725)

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

  **Call shape [`psa_hash_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13725):**

  ```lm2
  crypto\mbedtls\psa_hash_compute(input_alg input_input input_input_length input_hash input_hash_size input_hash_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L844) · [crypto.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c525885a58630df9).

- [`crypto\psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19663)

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

  **Call shape [`psa_hash_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19663):**

  ```lm2
  crypto\mbedtls\psa_hash_finish(input_operation input_hash input_hash_size input_hash_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1034) · [crypto.h:1076](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8f2d29dde693ab5).

- [`crypto\psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20701)

  Return an initial value for a hash operation object.

  **Call shape [`psa_hash_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20701):**

  ```lm2
  crypto\mbedtls\psa_hash_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L952) · [crypto.h:954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3256e59710e9a325).

- [`crypto\psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19638)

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

  **Call shape [`psa_hash_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19638):**

  ```lm2
  crypto\mbedtls\psa_hash_setup(input_operation input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L956) · [crypto.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1004)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b09c6411c0f6635).

- [`crypto\psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19617)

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

  **Call shape [`psa_hash_update`](../../docs/core_catalog/bindings/crypto.lm2#L19617):**

  ```lm2
  crypto\mbedtls\psa_hash_update(input_operation input_input input_input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1007) · [crypto.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1030)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9cad265ab36544c).

- [`crypto\psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19598)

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

  **Call shape [`psa_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L19598):**

  ```lm2
  crypto\mbedtls\psa_hash_verify(input_operation input_hash input_hash_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:1081](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1081) · [crypto.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9f77cb9a0e6312e).

### SHA-2

SHA-256 and SHA-512 have separate state and output sizes; update accepts the next input chunk.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `dst`, `src` | State of the selected SHA-2 variant; clone copies an intermediate computation. |
| `input`, `ilen`, `in`, `inlen`, `data` | Update reads the next bytes; internal_process takes a full block: 64 bytes for SHA-256 and 128 for SHA-512. |
| `is224`, `is384`, `output`, `out` | Is224 selects SHA-224 instead of SHA-256, and is384 selects SHA-384 instead of SHA-512. Follow the function’s output-buffer contract: SHA-256 APIs declare 32 bytes, and SHA-512 APIs declare 64. |
| `verbose` | A nonzero value enables detailed self-test output. |

- [`crypto\crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L2879)

  **Call shape [`crypto_hash_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L2879):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256(input_out input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L38) · [hash_sha256_cp.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L246)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_95f857204b37b4fc).

- [`crypto\crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6820)

  **Call shape [`crypto_hash_sha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6820):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha256.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b69266aa468fc95e).

- [`crypto\crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5381)

  **Call shape [`crypto_hash_sha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5381):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L52) · [hash_sha256_cp.c:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ea5d2941a3f7f43c).

- [`crypto\crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7910)

  **Call shape [`crypto_hash_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7910):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L42) · [hash_sha256_cp.c:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L177)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f366ff213529d8d2).

- [`crypto\crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6825)

  **Call shape [`crypto_hash_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6825):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha256.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0f0c8c4409573354).

- [`crypto\crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5369)

  **Call shape [`crypto_hash_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5369):**

  ```lm2
  crypto\libsodium\crypto_hash_sha256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha256.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha256.h#L46) · [hash_sha256_cp.c:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha256/cp/hash_sha256_cp.c#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df6c8df17efedd20).

- [`crypto\crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L2900)

  **Call shape [`crypto_hash_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L2900):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512(input_out input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L38) · [hash_sha512_cp.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e9838d728a64b785).

- [`crypto\crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6850)

  **Call shape [`crypto_hash_sha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6850):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha512.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f051f5c2bcd74c8).

- [`crypto\crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5459)

  **Call shape [`crypto_hash_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5459):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L52) · [hash_sha512_cp.c:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e1756a23d8a7cec).

- [`crypto\crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7940)

  **Call shape [`crypto_hash_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7940):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L42) · [hash_sha512_cp.c:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ef79d7b64756e47).

- [`crypto\crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6855)

  **Call shape [`crypto_hash_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6855):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha512.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_470548968e84e85f).

- [`crypto\crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5447)

  **Call shape [`crypto_hash_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5447):**

  ```lm2
  crypto\libsodium\crypto_hash_sha512_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha512.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha512.h#L46) · [hash_sha512_cp.c:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha512/cp/hash_sha512_cp.c#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_92a09b6955b1f336).

- [`crypto\mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19017)

  This function processes a single data block within the ongoing SHA-256 computation. This function is for internal use only.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha256_process`](../../docs/core_catalog/bindings/crypto.lm2#L19017):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha256_process(input_ctx input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L130) · [sha256.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b109b89716dca82).

- [`crypto\mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19170)

  This function processes a single data block within the ongoing SHA-512 computation. This function is for internal use only.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha512_process`](../../docs/core_catalog/bindings/crypto.lm2#L19170):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha512_process(input_ctx input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L131) · [sha512.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_63412c52608a7fb8).

- [`crypto\mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10266)

  The SHA-224 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha224_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10266):**

  ```lm2
  crypto\mbedtls\mbedtls_sha224_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L175) · [sha256.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dd34d33c707ffd6).

- [`crypto\mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L12046)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_sha256`](../../docs/core_catalog/bindings/crypto.lm2#L12046):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256(input_input input_ilen input_output input_is224)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.c:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L773) · [sha256.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0fcc607dc4263d4b).

- [`crypto\mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19001)

  This function clones the state of a SHA-256 context.

  **Call shape [`mbedtls_sha256_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19001):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L71) · [sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2274a9642a496a8c).

- [`crypto\mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19051)

  This function finishes the SHA-256 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19051):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.c:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L700) · [sha256.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d4142611c0895ad).

- [`crypto\mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L21672)

  This function clears a SHA-256 context.

  **Call shape [`mbedtls_sha256_free`](../../docs/core_catalog/bindings/crypto.lm2#L21672):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L62) · [sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2fcfc72f538e5198).

- [`crypto\mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L21678)

  This function initializes a SHA-256 context.

  **Call shape [`mbedtls_sha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L21678):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L55) · [sha256.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9b17265614d21da).

- [`crypto\mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10273)

  The SHA-256 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha256_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10273):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L185) · [sha256.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_671e6b335ea324ec).

- [`crypto\mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19065)

  This function starts a SHA-224 or SHA-256 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19065):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_starts(input_ctx input_is224)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.c:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L248) · [sha256.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9528e6a9b53078c9).

- [`crypto\mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19035)

  This function feeds an input buffer into an ongoing SHA-256 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L19035):**

  ```lm2
  crypto\mbedtls\mbedtls_sha256_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha256.c:645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha256.c#L645) · [sha256.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha256.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_252c9b4fe3fc997a).

- [`crypto\mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10280)

  The SHA-384 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha384_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10280):**

  ```lm2
  crypto\mbedtls\mbedtls_sha384_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L183) · [sha512.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_19264019035f4ed4).

- [`crypto\mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L12065)

  This function calculates the SHA-512 or SHA-384 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L12065):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512(input_input input_ilen input_output input_is384)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.c:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L887) · [sha512.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e82c281c56f24056).

- [`crypto\mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19136)

  This function clones the state of a SHA-512 context.

  **Call shape [`mbedtls_sha512_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19136):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L72) · [sha512.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29a57fccb8d68573).

- [`crypto\mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19186)

  This function finishes the SHA-512 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19186):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.c:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L814) · [sha512.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e879c12e86f44bf9).

- [`crypto\mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L21706)

  This function clears a SHA-512 context.

  **Call shape [`mbedtls_sha512_free`](../../docs/core_catalog/bindings/crypto.lm2#L21706):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L62) · [sha512.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_942c99ffd8d82af5).

- [`crypto\mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L21712)

  This function initializes a SHA-512 context.

  **Call shape [`mbedtls_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L21712):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L54) · [sha512.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ba318841d87ad5b).

- [`crypto\mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10294)

  The SHA-512 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha512_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10294):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L193) · [sha512.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00a4474fdd7edfe7).

- [`crypto\mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19200)

  This function starts a SHA-384 or SHA-512 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19200):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_starts(input_ctx input_is384)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.c:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L244) · [sha512.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7df63bd0dea8397c).

- [`crypto\mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19154)

  This function feeds an input buffer into an ongoing SHA-512 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L19154):**

  ```lm2
  crypto\mbedtls\mbedtls_sha512_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha512.c:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha512.c#L760) · [sha512.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha512.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_08fcf015cbce99be).

### SHA-3 and Keccak

This family includes operations on Keccak state and result-producing functions built on it.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `state`, `id`, `dst`, `src` | State holds SHA-3; Mbed TLS id selects its size, and clone copies state from src to dst. |
| `input`, `ilen`, `in`, `inlen` | Message bytes and their length. |
| `output`, `olen`, `out` | The output buffer receives the selected hash size. Libsodium SHA3-256/512 writes 32/64 bytes; Mbed TLS takes capacity olen. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L2886)

  **Call shape [`crypto_hash_sha3256`](../../docs/core_catalog/bindings/crypto.lm2#L2886):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256(input_out input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L28) · [hash_sha3.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d57bb3043ad5fbe9).

- [`crypto\crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6830)

  **Call shape [`crypto_hash_sha3256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6830):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha3.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1170f6d3d2021fea).

- [`crypto\crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5407)

  **Call shape [`crypto_hash_sha3256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5407):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L42) · [hash_sha3.c:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_89104bc4c8b0a7df).

- [`crypto\crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7920)

  **Call shape [`crypto_hash_sha3256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7920):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L32) · [hash_sha3.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_086b121892e32ee7).

- [`crypto\crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6835)

  **Call shape [`crypto_hash_sha3256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6835):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha3.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a69894b7b3632f56).

- [`crypto\crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5395)

  **Call shape [`crypto_hash_sha3256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5395):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L36) · [hash_sha3.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30b164620f72ae91).

- [`crypto\crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L2893)

  **Call shape [`crypto_hash_sha3512`](../../docs/core_catalog/bindings/crypto.lm2#L2893):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512(input_out input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L58) · [hash_sha3.c:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0407636f120105f4).

- [`crypto\crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6840)

  **Call shape [`crypto_hash_sha3512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6840):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha3.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_22023f12c73f53f4).

- [`crypto\crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5433)

  **Call shape [`crypto_hash_sha3512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5433):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_final(input_state input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L72) · [hash_sha3.c:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a0870bf61a990a1).

- [`crypto\crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7930)

  **Call shape [`crypto_hash_sha3512_init`](../../docs/core_catalog/bindings/crypto.lm2#L7930):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L62) · [hash_sha3.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L178)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3305ed985fa3d92e).

- [`crypto\crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6845)

  **Call shape [`crypto_hash_sha3512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6845):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_hash_sha3.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8061f4dab2a138a5).

- [`crypto\crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5421)

  **Call shape [`crypto_hash_sha3512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5421):**

  ```lm2
  crypto\libsodium\crypto_hash_sha3512_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_hash_sha3.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_hash_sha3.h#L66) · [hash_sha3.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_hash/sha3/hash_sha3.c#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_868943eed543030f).

- [`crypto\mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L13096)

  This function calculates the SHA-3 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3`](../../docs/core_catalog/bindings/crypto.lm2#L13096):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3(input_id input_input input_ilen input_output input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.c:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L376) · [sha3.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c8b59f7c02b51b1f).

- [`crypto\mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19077)

  This function clones the state of a SHA-3 context.

  **Call shape [`mbedtls_sha3_clone`](../../docs/core_catalog/bindings/crypto.lm2#L19077):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L74) · [sha3.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_043a04733372503d).

- [`crypto\mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19124)

  This function finishes the SHA-3 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_finish`](../../docs/core_catalog/bindings/crypto.lm2#L19124):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_finish(input_ctx input_output input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L112) · [sha3.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_319fda030e26ba0d).

- [`crypto\mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21689)

  This function clears a SHA-3 context.

  **Call shape [`mbedtls_sha3_free`](../../docs/core_catalog/bindings/crypto.lm2#L21689):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L65) · [sha3.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8723cc5d636245dc).

- [`crypto\mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21695)

  This function initializes a SHA-3 context.

  **Call shape [`mbedtls_sha3_init`](../../docs/core_catalog/bindings/crypto.lm2#L21695):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L58) · [sha3.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1cac73fbd9b2ed5).

- [`crypto\mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10287)

  Checkup routine for the algorithms implemented by this module: SHA3-224, SHA3-256, SHA3-384, SHA3-512.

  **Result:** 0 if successful, or 1 if the test failed.

  **Call shape [`mbedtls_sha3_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10287):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L159) · [sha3.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46a868fa94a5b351).

- [`crypto\mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19107)

  This function starts a SHA-3 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_starts`](../../docs/core_catalog/bindings/crypto.lm2#L19107):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_starts(input_ctx input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L267) · [sha3.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0666b050cd298d42).

- [`crypto\mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19093)

  This function feeds an input buffer into an ongoing SHA-3 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha3_update`](../../docs/core_catalog/bindings/crypto.lm2#L19093):**

  ```lm2
  crypto\mbedtls\mbedtls_sha3_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha3.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha3.c#L299) · [sha3.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha3.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d6cdb7ecbb4cd655).

### Short keyed hashes

These functions compute a short result using a supplied key.

| Arguments | Purpose and use |
| --- | --- |
| `in`, `inlen` | Input message bytes and their count. |
| `k` | A 16-byte SipHash key; keygen fills it with a new value. |
| `out` | SipHash-2-4 writes 8 bytes and SipHash-x-2-4 writes 16. Bytes/keybytes queries return the selected family’s sizes. |

- [`crypto\crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L3714)

  **Call shape [`crypto_shorthash`](../../docs/core_catalog/bindings/crypto.lm2#L3714):**

  ```lm2
  crypto\libsodium\crypto_shorthash(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_shorthash.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1382e5ff597851f8).

- [`crypto\crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7582)

  **Call shape [`crypto_shorthash_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7582):**

  ```lm2
  crypto\libsodium\crypto_shorthash_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_adbf3548fef99c63).

- [`crypto\crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7587)

  **Call shape [`crypto_shorthash_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7587):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_401e4b237c1345b7).

- [`crypto\crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2100)

  **Call shape [`crypto_shorthash_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2100):**

  ```lm2
  crypto\libsodium\crypto_shorthash_keygen(input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_shorthash.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_94ae35f17f5baa62).

- [`crypto\crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6135)

  **Call shape [`crypto_shorthash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6135):**

  ```lm2
  crypto\libsodium\crypto_shorthash_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_183f7e2526bf8917).

- [`crypto\crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L3722)

  **Call shape [`crypto_shorthash_siphash24`](../../docs/core_catalog/bindings/crypto.lm2#L3722):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_shorthash_siphash24.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bb7ee347a69aeee).

- [`crypto\crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7593)

  -- 64-bit output --

  **Call shape [`crypto_shorthash_siphash24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7593):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash_siphash24.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L14) · [crypto_shorthash_siphash24.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_22acf1124dc20a15).

- [`crypto\crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7598)

  **Call shape [`crypto_shorthash_siphash24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7598):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphash24_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash_siphash24.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L22)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed5a34d677bc745e).

- [`crypto\crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L3730)

  **Call shape [`crypto_shorthash_siphashx24`](../../docs/core_catalog/bindings/crypto.lm2#L3730):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24(input_out input_in input_inlen input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_shorthash_siphash24.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b01501328ec63eb3).

- [`crypto\crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7604)

  -- 128-bit output --

  **Call shape [`crypto_shorthash_siphashx24_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7604):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash_siphash24.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L30) · [crypto_shorthash_siphash24.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_61db3ef0fcc848b9).

- [`crypto\crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7609)

  **Call shape [`crypto_shorthash_siphashx24_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7609):**

  ```lm2
  crypto\libsodium\crypto_shorthash_siphashx24_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_shorthash_siphash24.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_shorthash_siphash24.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ab59f782e415a476).

### SHAKE and extendable output

The caller specifies the output length for functions supporting extendable output.

| Arguments | Purpose and use |
| --- | --- |
| `state`, `domain` | State holds SHAKE/TurboSHAKE; init_with_domain selects a domain-separation byte for the computation. |
| `in`, `inlen` | Update adds inlen input bytes before switching to squeeze. |
| `out`, `outlen` | Squeeze writes outlen bytes; later squeeze calls continue the same output stream. |

- [`crypto\crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L4538)

  **Call shape [`crypto_xof_shake128`](../../docs/core_catalog/bindings/crypto.lm2#L4538):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128(input_out input_outlen input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93a836c5988702f1).

- [`crypto\crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7811)

  **Call shape [`crypto_xof_shake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7811):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_blockbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e644f993f2530e0d).

- [`crypto\crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6173)

  **Call shape [`crypto_xof_shake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6173):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_domain_standard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake128.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_79ea91219824f03f).

- [`crypto\crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L7979)

  **Call shape [`crypto_xof_shake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L7979):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa465ecf37413e94).

- [`crypto\crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5817)

  **Call shape [`crypto_xof_shake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5817):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_init_with_domain(input_state input_domain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake128.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_57982193ec5716dd).

- [`crypto\crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5805)

  **Call shape [`crypto_xof_shake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5805):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_squeeze(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake128.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5ff996e491230b8c).

- [`crypto\crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7816)

  **Call shape [`crypto_xof_shake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7816):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56c9e7bf4e8f431d).

- [`crypto\crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5791)

  **Call shape [`crypto_xof_shake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5791):**

  ```lm2
  crypto\libsodium\crypto_xof_shake128_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake128.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake128.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b66edf1330c0f2f).

- [`crypto\crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L4547)

  One-shot API

  **Call shape [`crypto_xof_shake256`](../../docs/core_catalog/bindings/crypto.lm2#L4547):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256(input_out input_outlen input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L27) · [crypto_xof_shake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3783f8d2f82e4bd6).

- [`crypto\crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7821)

  **Call shape [`crypto_xof_shake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7821):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_blockbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2e97c50700611d79).

- [`crypto\crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6178)

  **Call shape [`crypto_xof_shake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6178):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_domain_standard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a259f870aec4a94).

- [`crypto\crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7990)

  Streaming API with standard domain

  **Call shape [`crypto_xof_shake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L7990):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L32) · [crypto_xof_shake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8264828249d86d9f).

- [`crypto\crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5858)

  Streaming API with custom domain

  **Call shape [`crypto_xof_shake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5858):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_init_with_domain(input_state input_domain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L36) · [crypto_xof_shake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a5d959876c1caa51).

- [`crypto\crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5845)

  **Call shape [`crypto_xof_shake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5845):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_squeeze(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30de41b83d1de438).

- [`crypto\crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826)

  **Call shape [`crypto_xof_shake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7826):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_shake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6ecc471b820c0130).

- [`crypto\crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5831)

  **Call shape [`crypto_xof_shake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5831):**

  ```lm2
  crypto\libsodium\crypto_xof_shake256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_shake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_shake256.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21a66c96a811a4b6).

- [`crypto\crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L4556)

  One-shot API

  **Call shape [`crypto_xof_turboshake128`](../../docs/core_catalog/bindings/crypto.lm2#L4556):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128(input_out input_outlen input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake128.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L27) · [crypto_xof_turboshake128.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e908d5477c3661cf).

- [`crypto\crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831)

  **Call shape [`crypto_xof_turboshake128_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7831):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_blockbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake128.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f41998f4f8ab1c89).

- [`crypto\crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6183)

  **Call shape [`crypto_xof_turboshake128_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6183):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_domain_standard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake128.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4f3184d46e464c7f).

- [`crypto\crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8001)

  Streaming API with standard domain

  **Call shape [`crypto_xof_turboshake128_init`](../../docs/core_catalog/bindings/crypto.lm2#L8001):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake128.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L32) · [crypto_xof_turboshake128.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_326fdb0e88f76312).

- [`crypto\crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5899)

  Streaming API with custom domain

  **Call shape [`crypto_xof_turboshake128_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5899):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_init_with_domain(input_state input_domain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake128.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L36) · [crypto_xof_turboshake128.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8d21f64eb02fb234).

- [`crypto\crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5886)

  **Call shape [`crypto_xof_turboshake128_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5886):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_squeeze(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake128.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d273fac014618487).

- [`crypto\crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7836)

  **Call shape [`crypto_xof_turboshake128_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7836):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake128.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a60dc5e9a26c7a50).

- [`crypto\crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5872)

  **Call shape [`crypto_xof_turboshake128_update`](../../docs/core_catalog/bindings/crypto.lm2#L5872):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake128_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake128.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake128.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7507491dfbbd387e).

- [`crypto\crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L4565)

  One-shot API

  **Call shape [`crypto_xof_turboshake256`](../../docs/core_catalog/bindings/crypto.lm2#L4565):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256(input_out input_outlen input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake256.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L27) · [crypto_xof_turboshake256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38fe4972efe96d07).

- [`crypto\crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7841)

  **Call shape [`crypto_xof_turboshake256_blockbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7841):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_blockbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake256.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b0ddad6d96311bc2).

- [`crypto\crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6188)

  **Call shape [`crypto_xof_turboshake256_domain_standard`](../../docs/core_catalog/bindings/crypto.lm2#L6188):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_domain_standard()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bd0eb82f2ac1d396).

- [`crypto\crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8012)

  Streaming API with standard domain

  **Call shape [`crypto_xof_turboshake256_init`](../../docs/core_catalog/bindings/crypto.lm2#L8012):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L32) · [crypto_xof_turboshake256.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6fcaf065b23f19f7).

- [`crypto\crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5940)

  Streaming API with custom domain

  **Call shape [`crypto_xof_turboshake256_init_with_domain`](../../docs/core_catalog/bindings/crypto.lm2#L5940):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_init_with_domain(input_state input_domain)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L36) · [crypto_xof_turboshake256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_51dde345cd220eb3).

- [`crypto\crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5927)

  **Call shape [`crypto_xof_turboshake256_squeeze`](../../docs/core_catalog/bindings/crypto.lm2#L5927):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_squeeze(input_state input_out input_outlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_848f1f02a905bfeb).

- [`crypto\crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846)

  **Call shape [`crypto_xof_turboshake256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7846):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_xof_turboshake256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_507d295a6f5a4429).

- [`crypto\crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5913)

  **Call shape [`crypto_xof_turboshake256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5913):**

  ```lm2
  crypto\libsodium\crypto_xof_turboshake256_update(input_state input_in input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_xof_turboshake256.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_xof_turboshake256.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91153fc25fc102bc).

### MD2, MD4 and MD5

Each algorithm has its own state, chunk processing and final result.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 16-byte MD5 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17237)

  MD5 process data block (internal use only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_internal_md5_process`](../../docs/core_catalog/bindings/crypto.lm2#L17237):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_md5_process(input_ctx input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L136) · [md5.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6079a66a6ea08f46).

- [`crypto\mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L12081)

  Output = MD5( input buffer )

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5`](../../docs/core_catalog/bindings/crypto.lm2#L12081):**

  ```lm2
  crypto\mbedtls\mbedtls_md5(input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.c:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L314) · [md5.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_efb58874df2e76df).

- [`crypto\mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17207)

  Clone (the state of) an MD5 context

  **Call shape [`mbedtls_md5_clone`](../../docs/core_catalog/bindings/crypto.lm2#L17207):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L74) · [md5.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_96ea8b7e6cea2255).

- [`crypto\mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17251)

  MD5 final digest

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17251):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L120) · [md5.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b0f459c60e80d0d).

- [`crypto\mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L21377)

  Clear MD5 context

  **Call shape [`mbedtls_md5_free`](../../docs/core_catalog/bindings/crypto.lm2#L21377):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L62) · [md5.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_872e82c1c56e0736).

- [`crypto\mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L21383)

  Initialize MD5 context

  **Call shape [`mbedtls_md5_init`](../../docs/core_catalog/bindings/crypto.lm2#L21383):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L7) · [md5.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f220489cb0b085a).

- [`crypto\mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_md5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10203):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.c:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/md5.c#L382) · [md5.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc4c752f7b206c5b).

- [`crypto\mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21368)

  MD5 context setup

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21368):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_starts(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L88) · [md5.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4d735a695f10ed0d).

- [`crypto\mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17223)

  MD5 process buffer

  **Result:** 0 if successful

  **Call shape [`mbedtls_md5_update`](../../docs/core_catalog/bindings/crypto.lm2#L17223):**

  ```lm2
  crypto\mbedtls\mbedtls_md5_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L102) · [md5.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md5.h#L116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6189ff8a94e6782).

### SHA-1

One-shot and streaming forms produce the result of the same selected algorithm.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `dst`, `src` | Ctx holds hash state; clone copies it from src to dst. |
| `input`, `ilen`, `data` | Input/ilen specifies the next message bytes; internal_process takes one full block of the selected hash. |
| `output`, `verbose` | Output receives the 20-byte SHA-1 result; verbose enables detailed self-test output. |

- [`crypto\mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18974)

  SHA-1 process data block (internal use only).

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_internal_sha1_process`](../../docs/core_catalog/bindings/crypto.lm2#L18974):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_sha1_process(input_ctx input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L153) · [sha1.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7a49e2983da107b).

- [`crypto\mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L12026)

  This function calculates the SHA-1 checksum of a buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1`](../../docs/core_catalog/bindings/crypto.lm2#L12026):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1(input_input input_ilen input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L351) · [sha1.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6397ebecfa78b385).

- [`crypto\mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18942)

  This function clones the state of a SHA-1 context.

  **Call shape [`mbedtls_sha1_clone`](../../docs/core_catalog/bindings/crypto.lm2#L18942):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_clone(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L84) · [sha1.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a989ca8767eb8772).

- [`crypto\mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18989)

  This function finishes the SHA-1 operation, and writes the result to the output buffer.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18989):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_finish(input_ctx input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L288) · [sha1.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_522831cbcb0b2f6d).

- [`crypto\mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L21655)

  This function clears a SHA-1 context.

  **Call shape [`mbedtls_sha1_free`](../../docs/core_catalog/bindings/crypto.lm2#L21655):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L69) · [sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8eb3406876532b8b).

- [`crypto\mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L21661)

  This function initializes a SHA-1 context.

  **Call shape [`mbedtls_sha1_init`](../../docs/core_catalog/bindings/crypto.lm2#L21661):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L7) · [sha1.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_551bf28c8ae056f1).

- [`crypto\mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10259)

  The SHA-1 checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_sha1_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10259):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L406) · [sha1.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bbefdb203fce0d67).

- [`crypto\mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21645)

  This function starts a SHA-1 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_starts`](../../docs/core_catalog/bindings/crypto.lm2#L21645):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_starts(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L47) · [sha1.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_319b4dd7342d3601).

- [`crypto\mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18959)

  This function feeds an input buffer into an ongoing SHA-1 checksum calculation.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_sha1_update`](../../docs/core_catalog/bindings/crypto.lm2#L18959):**

  ```lm2
  crypto\mbedtls\mbedtls_sha1_update(input_ctx input_input input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sha1.c:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/sha1.c#L235) · [sha1.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/sha1.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b7eb1f9c9f214f2).

### Keccak permutation

Operations initialize state, apply the permutation, and read or change its bytes.

| Arguments | Purpose and use |
| --- | --- |
| `state` | Keccak-f[1600] state contains 25 64-bit words; permutation updates it in place. |
| `bytes`, `offset`, `length` | Inject XORs input bytes into state, and extract reads bytes from it. Offset and length select a byte span in the state. |

- [`crypto\crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2397)

  **Call shape [`crypto_core_keccak1600_extract_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L2397):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_extract_bytes(input_state input_bytes input_offset input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_keccak1600.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fd746443603983d8).

- [`crypto\crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L7890)

  **Call shape [`crypto_core_keccak1600_init`](../../docs/core_catalog/bindings/crypto.lm2#L7890):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_init(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_keccak1600.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_807fd9887812d7b3).

- [`crypto\crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L7895)

  **Call shape [`crypto_core_keccak1600_permute_12`](../../docs/core_catalog/bindings/crypto.lm2#L7895):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_12(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_keccak1600.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_77de5e3beb292894).

- [`crypto\crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L7900)

  **Call shape [`crypto_core_keccak1600_permute_24`](../../docs/core_catalog/bindings/crypto.lm2#L7900):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_permute_24(input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_keccak1600.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d2fba2af27313a62).

- [`crypto\crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6650)

  **Call shape [`crypto_core_keccak1600_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6650):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_keccak1600.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6146eb8bcf25c1c2).

- [`crypto\crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5247)

  **Call shape [`crypto_core_keccak1600_xor_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L5247):**

  ```lm2
  crypto\libsodium\crypto_core_keccak1600_xor_bytes(input_state input_bytes input_offset input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_keccak1600.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_keccak1600.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f97ea33bfc7bf0d5).

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
