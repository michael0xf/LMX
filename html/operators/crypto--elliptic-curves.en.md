# Elliptic curves

Elliptic curves — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Elliptic-curve operations work with points, scalars and group parameters. Load the selected group and validate input points before computation; separate functions convert keys and points to and from their byte representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L27024) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-elliptic-curves"></a>
## Elliptic curves

### Ristretto255

Functions operate on encoded points and scalars of the Ristretto255 group.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r` | Encoded Ristretto255 points are 32 bytes; add/sub reads p/q and writes r, while is_valid_point checks p. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | A scalar is 32 bytes; reduce takes 64 bytes and writes 32. Arithmetic and unary scalar functions use a separate output buffer. |

- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4474)

  **Call shape [`crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4474):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_add(input_r input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-23)

  Source: [crypto_core_ristretto255.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa09f55e4f29a9af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7551)

  **Call shape [`crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7551):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [core_ristretto255.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-135)

  Source: [crypto_core_ristretto255.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8d86b97837ee45d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2326)

  **Call shape [`crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2326):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_is_valid_point(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-12)

  Source: [crypto_core_ristretto255.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a1428480f3d53039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7561)

  **Call shape [`crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7561):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_nonreducedscalarbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [core_ristretto255.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-141)

  Source: [crypto_core_ristretto255.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4c9d6a27845016e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8966)

  **Call shape [`crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8966):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_random(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-71)

  Source: [crypto_core_ristretto255.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e6aa843818e6bbff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4527)

  **Call shape [`crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4527):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_add(input_z input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-107)

  Source: [crypto_core_ristretto255.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8aefb97de31e4e12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4183)

  **Call shape [`crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L4183):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_complement(input_comp input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-100)

  Source: [crypto_core_ristretto255.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_34a1560d42fd138d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4315)

  **Call shape [`crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L4315):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_invert(input_recip input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-86)

  Source: [crypto_core_ristretto255.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb9613ab41f1c34a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4534)

  **Call shape [`crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4534):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_mul(input_z input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-121)

  Source: [crypto_core_ristretto255.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_99289ff30783b5cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4221)

  **Call shape [`crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L4221):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_negate(input_neg input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-93)

  Source: [crypto_core_ristretto255.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6575a66e45724680).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9033)

  **Call shape [`crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L9033):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_random(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-80)

  Source: [crypto_core_ristretto255.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L51)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f18b096d42366ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4333)

  The interval `s` is sampled from should be at least 317 bits to ensure almost uniformity of `r` over `L`.

  **Call shape [`crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L4333):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_reduce(input_r input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-128)

  Source: [crypto_core_ristretto255.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L87) · [crypto_core_ristretto255.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d11dfc02f116f33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4541)

  **Call shape [`crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4541):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_sub(input_z input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-114)

  Source: [crypto_core_ristretto255.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_35d8a7241f35facd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7566)

  **Call shape [`crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7566):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalarbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [core_ristretto255.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-153)

  Source: [crypto_core_ristretto255.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_31dd8ac3e730cb23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4481)

  **Call shape [`crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4481):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_sub(input_r input_p input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-43)

  Source: [crypto_core_ristretto255.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_71473e681d50c944).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4263)

  **Call shape [`crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L4263):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_from_hash(input_p input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [core_ristretto255.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-63)

  Source: [crypto_core_ristretto255.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a4f00f67c2fa2cc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7556)

  **Call shape [`crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7556):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_hashbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [core_ristretto255.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-147)

  Source: [crypto_core_ristretto255.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ristretto255.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5934a33e30e39748).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Curve groups, points and keys

Load group parameters, prepare a point or key and use the matching representation.

| Arguments | Purpose and use |
| --- | --- |
| `grp`, `grp_id`, `grpid`, `curve`, `family`, `bits`, `id`, `name`, `tls_id` | A group defines curve parameters; select it by internal ID, name or TLS ID. Bits specifies the selected representation’s width. |
| `P`, `Q`, `R`, `G`, `x`, `y`, `m`, `n`, `d` | ECP operations read points and scalars and write result R. X/y are point coordinates, d is a private scalar, and m/n are multipliers. |
| `key`, `pub`, `prv`, `secret_key`, `seed` | A keypair holds private/public components; a seed selects reproducible Monocypher key-material generation. |
| `hidden`, `curve`, `tweak` | Elligator maps hidden bytes to curve or finds a hidden representation; tweak selects a reverse-mapping variant. |
| `buf`, `buflen`, `ilen`, `olen`, `format` | Read/write handles an encoded point or group through a byte buffer; format selects representation, and olen receives the written length. |
| `rs_ctx`, `ops`, `max_ops`, `f_rng`, `p_rng` | A restart context and operation limit retain work between calls; an RNG is passed with its state. |
| `pt`, `ctx`, `dst`, `src`, `radix`, `len`, `blen` | `pt` is the point to read, write, check or release; `ctx` is restart state. Group copying reads `src` and updates `dst`. `radix` selects the coordinate-string base; `len` bounds TLS input, and `blen` is output capacity, in bytes. |
| `verbose` | A nonzero value enables self-test result output. |

- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27942)

  Easy to use key pair generation

  **Call shape [`crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L27942):**

  ```lm2
  crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2746)

  Source: [monocypher.h:313](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L313) · [monocypher.h:314](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_cce8dc061933a130).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_key_pair](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L314)

- [`crypto\crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L27677)

  **Call shape [`crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L27677):**

  ```lm2
  crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2655)

  Source: [monocypher.h:309](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_df3d146475a350d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_map](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L309)

- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L27820)

  **Call shape [`crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L27820):**

  ```lm2
  crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [monocypher.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2715)

  Source: [monocypher.h:310](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_96bd24b8a048b54f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [Repository: monocypher: crypto_elligator_rev](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L310)

- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14166)

  Convert an ECC curve identifier from the PSA encoding to Mbed TLS.

  **Result:** If the curve is supported in the PSA API, this function
  returns the corresponding Mbed TLS elliptic curve
  identifier (`MBEDTLS_ECP_DP_xxx`).
  #MBEDTLS_ECP_DP_NONE if the combination of `curve`
  and `bits` is not supported.

  **Call shape [`mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L14166):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_from_psa(input_family input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_util.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-262)

  Source: [psa_util.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L90) · [psa_util.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2968f8571901bc92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13273)

  Convert an ECC curve identifier from the Mbed TLS encoding to PSA.

  **Result:** If the curve is supported in the PSA API, this function
  returns the proper PSA curve identifier
  (`PSA_ECC_FAMILY_xxx`). This holds even if the curve is
  not supported by the ECP module.
  `0` if the curve is not supported in the PSA API.

  **Call shape [`mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L13273):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_to_psa(input_grpid input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_util.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-189)

  Source: [psa_util.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L75) · [psa_util.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c8a351199b1867c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L14788)

  Internal; for restartable functions in other modules. Check and update basic ops budget.

  **Result:** `0` if doing `ops` basic ops is still allowed,
  #MBEDTLS_ERR_ECP_IN_PROGRESS otherwise.

  **Call shape [`mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L14788):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_budget(input_grp input_rs_ctx input_ops)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-248)

  Source: [ecp.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L245) · [ecp.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3c2c10cc5b99dad7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14731)

  This function checks that an `mbedtls_mpi` is a valid private key for this curve.

  **Result:** `0` if the point is a valid private key.
  #MBEDTLS_ERR_ECP_INVALID_KEY if the point is not a valid
  private key for the given curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14731):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_privkey(input_grp input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3022)

  Source: [ecp.c:3019](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3019) · [ecp.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1132)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d522dfc4c5e89843).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L14874)

  This function checks that the keypair objects pub and `prv` have the same group and the same public point, and that the private key in prv is consistent with the public key.

  **Result:** `0` on success, meaning that the keys are valid and match.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the keys are invalid or do not match.
  An `MBEDTLS_ERR_ECP_XXX` or an `MBEDTLS_ERR_MPI_XXX`
  error code on calculation failure.

  **Call shape [`mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L14874):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pub_priv(input_pub input_prv input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3357)

  Source: [ecp.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1421) · [ecp.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1441)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e63fcabf8a388777).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L14663)

  This function checks that a point is a valid public key on this curve.

  **Result:** `0` if the point is a valid public key.
  #MBEDTLS_ERR_ECP_INVALID_KEY if the point is not
  a valid public key for the given curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L14663):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pubkey(input_grp input_pt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2998)

  Source: [ecp.c:2995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2995) · [ecp.h:1102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_385c1d451f7a7063).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18701)

  This function copies the contents of point `Q` into point `P.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code for other kinds of failure.

  **Call shape [`mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18701):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_copy(input_P input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-619)

  Source: [ecp.c:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L616) · [ecp.h:658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac5e65aff796b3b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L12087)

  This function retrieves curve information from an internal group identifier.

  **Result:** The associated curve information on success.
  NULL on failure.

  **Upstream usage excerpt:**

  ```c
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
      mbedtls_ecp_curve_info_from_grp_id(grp_id);
  mbedtls_printf(" ok (key size: %d bits)\n", (int) curve_info->bit_size);

  dump_pubkey("  + Public key: ", &ctx_sign);

  /*
   * Compute message hash
   */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L12087):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_grp_id(input_grp_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-430)

  Source: [ecp.c:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L427) · [ecp.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d99abb5ae782f855).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10930)

  This function retrieves curve information from a human-readable name.

  **Result:** The associated curve information on success.
  NULL on failure.

  **Call shape [`mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10930):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_name(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-466)

  Source: [ecp.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L463) · [ecp.h:578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_153584442e40bbfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L25559)

  This function retrieves curve information from a TLS NamedCurve value.

  **Result:** The associated curve information on success.
  NULL on failure.

  **Call shape [`mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L25559):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_tls_id(input_tls_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-448)

  Source: [ecp.c:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L445) · [ecp.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7dea69156f7471b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L23318)

  This function retrieves the information defined in mbedtls_ecp_curve_info() for all supported curves.

  **Result:** A statically allocated array. The last entry is 0.

  **Call shape [`mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L23318):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_list()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ecp.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-398)

  Source: [ecp.c:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L395) · [ecp.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L526)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55036666b1311c95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L14896)

  This function exports generic key-pair parameters.

  **Result:** `0` on success,
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if key id doesn't
  correspond to a known group.
  Another negative error code on other kinds of failure.

  **Upstream usage excerpt:**

  ```c
   * context only needs the public key (Q), and not the private key (d).
   */
  mbedtls_printf("  . Preparing verification context...");
  fflush(stdout);

  if ((ret = mbedtls_ecp_export(&ctx_sign, NULL, NULL, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_export returned %d\n", ret);
      goto exit;
  }

  if ((ret = mbedtls_ecp_set_public_key(grp_id, &ctx_verify, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_set_public_key returned %d\n", ret);
      goto exit;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L14896):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_export(input_key input_grp input_d input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3413)

  Source: [ecp.c:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3410) · [ecp.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_37548579c5b2134c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L13257)

  This function generates an ECP key.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L13257):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_key(input_grp_id input_key input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3160)

  Source: [ecp.h:1235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1235) · [ecp.h:1248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1248)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac231216d808079a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18490)

  This function generates an ECP keypair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L18490):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3149)

  Source: [ecp.h:1207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1207) · [ecp.h:1230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e586bb0570a4e82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L18322)

  This function generates a keypair with a configurable base point.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L18322):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair_base(input_grp input_G input_d input_Q input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3132)

  Source: [ecp.h:1174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1174) · [ecp.h:1201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eb58e547a7d25ae9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14807)

  This function generates a private key.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L14807):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_privkey(input_grp input_d input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3108)

  Source: [ecp.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1154) · [ecp.h:1169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_54fa5b2f8a1c3cf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23988)

  Get the type of a curve

  **Call shape [`mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L23988):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_get_type(input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-488)

  Source: [ecp.c:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L485) · [ecp.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a4237da61dd98f33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L23978)

  This function checks if domain parameter A of the curve is -3.

  **Result:** `1` if  A = -3 .
  `0` Otherwise.

  **Call shape [`mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L23978):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_a_is_minus_3(input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ecp.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1011)

  Source: [ecp.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L996) · [ecp.h:1011](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1011)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_311b81a8d51411cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18297)

  This function copies the contents of group `src` into group `dst.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18297):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_copy(input_dst input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-633)

  Source: [ecp.c:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L630) · [ecp.h:671](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L671)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a267afd41c910b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L24760)

  This function frees the components of an ECP group.

  **Call shape [`mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L24760):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_free(input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-573)

  Source: [ecp.c:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L570) · [ecp.h:621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L621)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9b456eeb8f9d74c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L24766)

  This function initializes an ECP group context without loading any domain parameters.

  **Call shape [`mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L24766):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_init(input_grp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-514)

  Source: [ecp.c:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L511) · [ecp.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_415c3aa9c7c2692f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L18282)

  This function sets up an ECP group context from a standardized set of domain parameters.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if `id` doesn't
  correspond to a known group.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L18282):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_load(input_grp input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp_curves.c:4754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp_curves.c&lang=en#line-4754)

  Source: [ecp_curves.c:4751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp_curves.c#L4751) · [ecp.h:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f97e209b25d3559).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L23329)

  This function retrieves the list of internal group identifiers of all supported curves in the order of preference.

  **Result:** A statically allocated array,
  terminated with MBEDTLS_ECP_DP_NONE.

  **Call shape [`mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L23329):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_grp_id_list()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ecp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-406)

  Source: [ecp.c:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L403) · [ecp.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9b73a06cfe2548a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24795)

  This function checks if a point is the point at infinity.

  **Result:** `1` if the point is zero.
  `0` if the point is non-zero.
  A negative error code on failure.

  **Call shape [`mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24795):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_is_zero(input_pt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-655)

  Source: [ecp.c:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L652) · [ecp.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9de9a19508f4f61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L18644)

  Calculate the public key from a private key in a key pair.

  **Result:** `0` on success. The key pair object can be used for
  operations that require the public key.
  An `MBEDTLS_ERR_ECP_XXX` or an `MBEDTLS_ERR_MPI_XXX`
  error code on calculation failure.

  **Call shape [`mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L18644):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_calc_public(input_key input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3395)

  Source: [ecp.h:1445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1445) · [ecp.h:1458](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1458)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6fae71d450cc8bdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L24777)

  This function frees the components of a key pair.

  **Call shape [`mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L24777):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_free(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-605)

  Source: [ecp.c:602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L602) · [ecp.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L630)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ebb17a4c941fc86b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L24001)

  Query the group that a key pair belongs to.

  **Result:** The group ID for the group registered in the key pair
  object.
  This is `MBEDTLS_ECP_DP_NONE` if no group has been set
  in the key pair object.

  **Upstream usage excerpt:**

  ```c
                                  mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_genkey returned %d\n", ret);
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
      mbedtls_ecp_curve_info_from_grp_id(grp_id);
  mbedtls_printf(" ok (key size: %d bits)\n", (int) curve_info->bit_size);

  dump_pubkey("  + Public key: ", &ctx_sign);

  /*
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L24001):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_get_group_id(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3404)

  Source: [ecp.h:1462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1462) · [ecp.h:1471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_65d78ebfddb67f57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L24783)

  This function initializes a key pair as an invalid one.

  **Call shape [`mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L24783):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_init(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-536)

  Source: [ecp.c:533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L533) · [ecp.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_59452823e06fad5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L18403)

  This function performs a scalar multiplication of a point by an integer: `R` = `m` * `P.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` is not a valid private
  key, or `P` is not a valid public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L18403):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul(input_grp input_R input_m input_P input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2683)

  Source: [ecp.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L927) · [ecp.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L956)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68954d79a98955b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18351)

  This function performs multiplication of a point by an integer: `R` = `m` * `P` in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` is not a valid private
  key, or `P` is not a valid public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18351):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul_restartable(input_grp input_R input_m input_P input_f_rng input_p_rng input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2668)

  Source: [ecp.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L960) · [ecp.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L990)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aa8bbc0fdb333eec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L18377)

  This function performs multiplication and addition of two points by integers: `R` = `m` * `P` + `n` * `Q`

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` or `n` are not
  valid private keys, or `P` or `Q` are not valid public
  keys.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if `grp` does not
  designate a short Weierstrass curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L18377):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd(input_grp input_R input_m input_P input_n input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2875)

  Source: [ecp.c:2871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2871) · [ecp.h:1016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1016)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9782ed728d33098).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18433)

  This function performs multiplication and addition of two points by integers: `R` = `m` * `P` + `n` * `Q` in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` or `n` are not
  valid private keys, or `P` or `Q` are not valid public
  keys.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if `grp` does not
  designate a short Weierstrass curve.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18433):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd_restartable(input_grp input_R input_m input_P input_n input_Q input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2771)

  Source: [ecp.c:2767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L2767) · [ecp.h:1055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_928b7f5ff8a5415c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L24015)

  This function compares two points.

  **Result:** `0` if the points are equal.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the points are not equal.

  **Call shape [`mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L24015):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_cmp(input_P input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-663)

  Source: [ecp.c:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L660) · [ecp.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6f7c6a793af17ce2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L24812)

  This function frees the components of a point.

  **Upstream usage excerpt:**

  ```c

  exit:

      mbedtls_ecdsa_free(&ctx_verify);
      mbedtls_ecdsa_free(&ctx_sign);
      mbedtls_ecp_point_free(&Q);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_ECDSA_C && MBEDTLS_ENTROPY_C && MBEDTLS_CTR_DRBG_C &&
            ECPARAMS */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L24812):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_free(input_pt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-546)

  Source: [ecp.c:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L543) · [ecp.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2946f2d8f35d5a62).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L24818)

  This function initializes a point as zero.

  **Upstream usage excerpt:**

  ```c
  {
      int ret = 1;
      int exit_code = MBEDTLS_EXIT_FAILURE;
      mbedtls_ecdsa_context ctx_sign, ctx_verify;
      mbedtls_ecp_point Q;
      mbedtls_ecp_point_init(&Q);
      mbedtls_entropy_context entropy;
      mbedtls_ctr_drbg_context ctr_drbg;
      unsigned char message[100];
      unsigned char hash[32];
      unsigned char sig[MBEDTLS_ECDSA_MAX_LEN];
      size_t sig_len;
      const char *pers = "ecdsa";
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L24818):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_init(input_pt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-504)

  Source: [ecp.c:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L501) · [ecp.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f888b1fdf3054141).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14772)

  This function imports a point from unsigned binary data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the input is invalid.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the import for the
  given group is not implemented.

  **Call shape [`mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14772):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_binary(input_grp input_P input_buf input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-771)

  Source: [ecp.c:768](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L768) · [ecp.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_779325a215395ebd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18686)

  This function imports a non-zero point from two ASCII strings.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_MPI_XXX` error code on failure.

  **Call shape [`mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18686):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_string(input_P input_radix input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-678)

  Source: [ecp.c:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L675) · [ecp.h:722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L722)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1163f5ae0dda74bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14690)

  This function exports a point into unsigned binary data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the output buffer
  is too small to hold the point.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the point format
  or the export for the given group is not implemented.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L14690):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_write_binary(input_grp input_P input_format input_olen input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-693)

  Source: [ecp.c:690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L690) · [ecp.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d9174f5bcac12ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L13216)

  This function reads an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY error if the key is
  invalid.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the operation for
  the group is not implemented.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L13216):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_read_key(input_grp_id input_key input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3196)

  Source: [ecp.c:3193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3193) · [ecp.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_036d0a4581c28da5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24829)

  Free the components of a restart context.

  **Call shape [`mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L24829):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-230)

  Source: [ecp.c:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L227) · [ecp.h:648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4c9d31a9db018b8e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24835)

  Initialize a restart context.

  **Call shape [`mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L24835):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-219)

  Source: [ecp.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L216) · [ecp.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cea12488874123f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L23195)

  Check if restart is enabled (max_ops != 0)

  **Result:** `0` if `max_ops` == 0 (restart disabled)
  `1` otherwise (restart enabled)

  **Call shape [`mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L23195):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_is_enabled()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [ecp.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-118)

  Source: [ecp.c:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L115) · [ecp.h:512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e2939d27bed53d53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11576)

  The ECP checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11576):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3548)

  Source: [ecp.c:3545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3545) · [ecp.h:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_09db9424730871e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L25547)

  Set the maximum number of basic operations done in a row.

  **Call shape [`mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L25547):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_max_ops(input_max_ops)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-110)

  Source: [ecp.c:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L107) · [ecp.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_53b00dc6b21c7ae9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13238)

  Set the public key in a key pair object.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if `key` does not
  match `grp_id.`
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the operation for
  the group is not implemented.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Upstream usage excerpt:**

  ```c
  if ((ret = mbedtls_ecp_export(&ctx_sign, NULL, NULL, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_export returned %d\n", ret);
      goto exit;
  }

  if ((ret = mbedtls_ecp_set_public_key(grp_id, &ctx_verify, &Q)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecp_set_public_key returned %d\n", ret);
      goto exit;
  }

  /*
   * Verify signature
   */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13238):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_public_key(input_grp_id input_key input_Q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3172)

  Source: [ecp.h:1252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1252) · [ecp.h:1280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b09d0dae692de071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24803)

  This function sets a point to the point at infinity.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L24803):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_zero(input_pt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-641)

  Source: [ecp.c:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L638) · [ecp.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a1bcd10ef50f846).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L18196)

  This function sets up an ECP group context from a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the group is not
  recognized.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L18196):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group(input_grp input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-913)

  Source: [ecp.c:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L910) · [ecp.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32f7543033ee379b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L18267)

  This function extracts an elliptic curve group ID from a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the group is not
  recognized.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L18267):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group_id(input_grp input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-929)

  Source: [ecp.c:925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L925) · [ecp.h:884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L884)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_80997a041782b4ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L14751)

  This function imports a point from a TLS ECPoint record.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_MPI_XXX` error code on initialization
  failure.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.

  **Call shape [`mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L14751):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_point(input_grp input_pt input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-846)

  Source: [ecp.c:840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L840) · [ecp.h:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L796)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2b183f04ff05328e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L14827)

  This function exports an elliptic curve as a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the output
  buffer is too small to hold the exported group.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L14827):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_group(input_grp input_olen input_buf input_blen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-966)

  Source: [ecp.c:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L963) · [ecp.h:905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d10d223c023c8899).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L14715)

  This function exports a point as a TLS ECPoint record defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the input is invalid.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the target buffer
  is too small to hold the exported point.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L14715):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_point(input_grp input_pt input_format input_olen input_buf input_blen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-879)

  Source: [ecp.c:873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L873) · [ecp.h:818](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L818)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_292970cac4b0d0d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L18668)

  This function exports an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL or
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the `key`
  representation is larger than the available space in `buf.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L18668):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key(input_key input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3277)

  Source: [ecp.c:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3273) · [ecp.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3564a9b0b6f64d21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14917)

  This function exports an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the `key`
  representation is larger than the available space in `buf.`
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if no private key is
  set in `key.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14917):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key_ext(input_key input_olen input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3309)

  Source: [ecp.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1369) · [ecp.h:1388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1388)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_943c031142efc9fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14851)

  This function exports an elliptic curve public key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the output buffer
  is too small to hold the point.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the point format
  or the export for the given group is not implemented.
  Another negative error code on other kinds of failure.

  **Upstream usage excerpt:**

  ```c
  static void dump_pubkey(const char *title, mbedtls_ecdsa_context *key)
  {
      unsigned char buf[300];
      size_t len;

      if (mbedtls_ecp_write_public_key(key, MBEDTLS_ECP_PF_UNCOMPRESSED,
                                       &len, buf, sizeof(buf)) != 0) {
          mbedtls_printf("internal error\n");
          return;
      }

      dump_buf(title, buf, len);
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14851):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_public_key(input_key input_format input_olen input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ecp.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3344)

  Source: [ecp.c:3341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecp.c#L3341) · [ecp.h:1391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecp.h#L1391)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8eeaa04b189036c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
