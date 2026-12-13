# Elliptic curves

Elliptic curves — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Elliptic-curve operations work with points, scalars and group parameters. Load the selected group and validate input points before computation; separate functions convert keys and points to and from their byte representations.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-elliptic-curves"></a>
## Elliptic curves

### Ristretto255

Functions operate on encoded points and scalars of the Ristretto255 group.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r` | Encoded Ristretto255 points are 32 bytes; add/sub reads p/q and writes r, while is_valid_point checks p. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | A scalar is 32 bytes; reduce takes 64 bytes and writes 32. Arithmetic and unary scalar functions use a separate output buffer. |

- [`crypto\crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4048)

  **Call shape [`crypto_core_ristretto255_add`](../../docs/core_catalog/bindings/crypto.lm2#L4048):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_add(input_r input_p input_q)
  ```

  **C implementation:** [core_ristretto255.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-23)

  Source: [crypto_core_ristretto255.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-32) · [LMX adapter: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa09f55e4f29a9af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Call shape [`crypto_core_ristretto255_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_bytes()
  ```

  **C implementation:** [core_ristretto255.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-135)

  Source: [crypto_core_ristretto255.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8d86b97837ee45d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2178)

  **Call shape [`crypto_core_ristretto255_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2178):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_is_valid_point(input_p)
  ```

  <a id="worked-capi_a1428480f3d53039"></a>
  **LMX example · `crypto_core_ristretto255_is_valid_point`**

  Record the answer from `crypto_core_ristretto255_is_valid_point` and count true results.

  ```lm2
  int: matches := 0
  int: flag := crypto\libsodium\crypto_core_ristretto255_is_valid_point(p)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [core_ristretto255.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-12)

  Source: [crypto_core_ristretto255.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-28) · [LMX adapter: crypto.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a1428480f3d53039).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Call shape [`crypto_core_ristretto255_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_nonreducedscalarbytes()
  ```

  **C implementation:** [core_ristretto255.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-141)

  Source: [crypto_core_ristretto255.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4c9d6a27845016e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8595)

  **Call shape [`crypto_core_ristretto255_random`](../../docs/core_catalog/bindings/crypto.lm2#L8595):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_random(input_p)
  ```

  **C implementation:** [core_ristretto255.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-71)

  Source: [crypto_core_ristretto255.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-47) · [LMX adapter: crypto.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e6aa843818e6bbff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4102)

  **Call shape [`crypto_core_ristretto255_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4102):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_add(input_z input_x input_y)
  ```

  **C implementation:** [core_ristretto255.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-107)

  Source: [crypto_core_ristretto255.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-70) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8aefb97de31e4e12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3757)

  **Call shape [`crypto_core_ristretto255_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3757):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_complement(input_comp input_s)
  ```

  **C implementation:** [core_ristretto255.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-100)

  Source: [crypto_core_ristretto255.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-65) · [LMX adapter: crypto.lm2:3745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_34a1560d42fd138d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3889)

  **Call shape [`crypto_core_ristretto255_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3889):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_invert(input_recip input_s)
  ```

  **C implementation:** [core_ristretto255.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-86)

  Source: [crypto_core_ristretto255.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-55) · [LMX adapter: crypto.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cb9613ab41f1c34a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4109)

  **Call shape [`crypto_core_ristretto255_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4109):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_mul(input_z input_x input_y)
  ```

  **C implementation:** [core_ristretto255.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-121)

  Source: [crypto_core_ristretto255.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-82) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_99289ff30783b5cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3795)

  **Call shape [`crypto_core_ristretto255_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3795):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_negate(input_neg input_s)
  ```

  **C implementation:** [core_ristretto255.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-93)

  Source: [crypto_core_ristretto255.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-60) · [LMX adapter: crypto.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6575a66e45724680).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8662)

  **Call shape [`crypto_core_ristretto255_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8662):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_random(input_r)
  ```

  **C implementation:** [core_ristretto255.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-80)

  Source: [crypto_core_ristretto255.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-51) · [LMX adapter: crypto.lm2:8653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f18b096d42366ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3907)

  The interval `s` is sampled from should be at least 317 bits to ensure almost uniformity of `r` over `L`.

  **Call shape [`crypto_core_ristretto255_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3907):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_reduce(input_r input_s)
  ```

  **C implementation:** [core_ristretto255.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-128)

  Source: [crypto_core_ristretto255.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-87) · [LMX adapter: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3893) · [crypto_core_ristretto255.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-92) · [LMX adapter: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9d11dfc02f116f33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4116)

  **Call shape [`crypto_core_ristretto255_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4116):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalar_sub(input_z input_x input_y)
  ```

  **C implementation:** [core_ristretto255.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-114)

  Source: [crypto_core_ristretto255.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-76) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_35d8a7241f35facd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Call shape [`crypto_core_ristretto255_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_scalarbytes()
  ```

  **C implementation:** [core_ristretto255.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-153)

  Source: [crypto_core_ristretto255.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_31dd8ac3e730cb23).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4055)

  **Call shape [`crypto_core_ristretto255_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4055):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_sub(input_r input_p input_q)
  ```

  **C implementation:** [core_ristretto255.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-43)

  Source: [crypto_core_ristretto255.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-37) · [LMX adapter: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_71473e681d50c944).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3837)

  **Call shape [`crypto_core_ristretto255_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3837):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_from_hash(input_p input_r)
  ```

  **C implementation:** [core_ristretto255.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-63)

  Source: [crypto_core_ristretto255.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-42) · [LMX adapter: crypto.lm2:3822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3822)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a4f00f67c2fa2cc5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Call shape [`crypto_core_ristretto255_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185):**

  ```lm2
  crypto\libsodium\crypto_core_ristretto255_hashbytes()
  ```

  **C implementation:** [core_ristretto255.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ristretto255.c&lang=en#line-147)

  Source: [crypto_core_ristretto255.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ristretto255.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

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

- [`crypto\crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26720)

  Easy to use key pair generation

  **Call shape [`crypto_elligator_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26720):**

  ```lm2
  crypto\monocypher\crypto_elligator_key_pair(input_hidden input_secret_key input_seed)
  ```

  **C implementation:** [monocypher.c:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2746)

  Source: [monocypher.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-313) · [LMX adapter: crypto.lm2:26710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710) · [monocypher.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-314) · [LMX adapter: crypto.lm2:26710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_cce8dc061933a130).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:314 (monocypher: crypto_elligator_key_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-314) · [LMX adapter: crypto.lm2:26710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26710)

- [`crypto\crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L26449)

  **Call shape [`crypto_elligator_map`](../../docs/core_catalog/bindings/crypto.lm2#L26449):**

  ```lm2
  crypto\monocypher\crypto_elligator_map(input_curve input_hidden)
  ```

  **C implementation:** [monocypher.c:2655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2655)

  Source: [monocypher.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-309) · [LMX adapter: crypto.lm2:26443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26443)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_df3d146475a350d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:309 (monocypher: crypto_elligator_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-309) · [LMX adapter: crypto.lm2:26443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26443)

- [`crypto\crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L26593)

  **Call shape [`crypto_elligator_rev`](../../docs/core_catalog/bindings/crypto.lm2#L26593):**

  ```lm2
  crypto\monocypher\crypto_elligator_rev(input_hidden input_curve input_tweak)
  ```

  **C implementation:** [monocypher.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2715)

  Source: [monocypher.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-310) · [LMX adapter: crypto.lm2:26584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26584)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_96bd24b8a048b54f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:310 (monocypher: crypto_elligator_rev)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-310) · [LMX adapter: crypto.lm2:26584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26584)

- [`crypto\mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12891)

  Convert an ECC curve identifier from the PSA encoding to Mbed TLS.

  **Result:** If the curve is supported in the PSA API, this function
  returns the corresponding Mbed TLS elliptic curve
  identifier (`MBEDTLS_ECP_DP_xxx`).
  #MBEDTLS_ECP_DP_NONE if the combination of `curve`
  and `bits` is not supported.

  **Call shape [`mbedtls_ecc_group_from_psa`](../../docs/core_catalog/bindings/crypto.lm2#L12891):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_from_psa(input_family input_bits)
  ```

  **C implementation:** [psa_util.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-262)

  Source: [psa_util.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-90) · [LMX adapter: crypto.lm2:12880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12880) · [psa_util.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-102) · [LMX adapter: crypto.lm2:12880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2968f8571901bc92).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L11998)

  Convert an ECC curve identifier from the Mbed TLS encoding to PSA.

  **Result:** If the curve is supported in the PSA API, this function
  returns the proper PSA curve identifier
  (`PSA_ECC_FAMILY_xxx`). This holds even if the curve is
  not supported by the ECP module.
  `0` if the curve is not supported in the PSA API.

  **Call shape [`mbedtls_ecc_group_to_psa`](../../docs/core_catalog/bindings/crypto.lm2#L11998):**

  ```lm2
  crypto\mbedtls\mbedtls_ecc_group_to_psa(input_grpid input_bits)
  ```

  **C implementation:** [psa_util.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-189)

  Source: [psa_util.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-75) · [LMX adapter: crypto.lm2:11987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11987) · [psa_util.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-87) · [LMX adapter: crypto.lm2:11987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11987)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c8a351199b1867c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L13514)

  Internal; for restartable functions in other modules. Check and update basic ops budget.

  **Result:** `0` if doing `ops` basic ops is still allowed,
  #MBEDTLS_ERR_ECP_IN_PROGRESS otherwise.

  **Call shape [`mbedtls_ecp_check_budget`](../../docs/core_catalog/bindings/crypto.lm2#L13514):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_budget(input_grp input_rs_ctx input_ops)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check if we can do the next step

  </details>

  **C implementation:** [ecp.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-248)

  Source: [ecp.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-245) · [ecp.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-380) · [LMX adapter: crypto.lm2:13503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13503)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3c2c10cc5b99dad7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L13457)

  This function checks that an `mbedtls_mpi` is a valid private key for this curve.

  **Result:** `0` if the point is a valid private key.
  #MBEDTLS_ERR_ECP_INVALID_KEY if the point is not a valid
  private key for the given curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_check_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L13457):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_privkey(input_grp input_d)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check that an mbedtls_mpi is valid as a private key

  note: This function uses bare components rather than an
  ::mbedtls_ecp_keypair structure to ease use with other
  structures, such as ::mbedtls_ecdh_context or
  ::mbedtls_ecdsa_context.

  </details>

  **C implementation:** [ecp.c:3022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3022)

  Source: [ecp.c:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3019) · [ecp.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1132) · [LMX adapter: crypto.lm2:13446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13446)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d522dfc4c5e89843).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L13600)

  This function checks that the keypair objects pub and `prv` have the same group and the same public point, and that the private key in prv is consistent with the public key.

  **Result:** `0` on success, meaning that the keys are valid and match.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the keys are invalid or do not match.
  An `MBEDTLS_ERR_ECP_XXX` or an `MBEDTLS_ERR_MPI_XXX`
  error code on calculation failure.

  **Call shape [`mbedtls_ecp_check_pub_priv`](../../docs/core_catalog/bindings/crypto.lm2#L13600):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pub_priv(input_pub input_prv input_f_rng input_p_rng)
  ```

  **C implementation:** [ecp.c:3357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3357)

  Source: [ecp.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1421) · [LMX adapter: crypto.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13582) · [ecp.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1441) · [LMX adapter: crypto.lm2:13582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e63fcabf8a388777).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L13389)

  This function checks that a point is a valid public key on this curve.

  **Result:** `0` if the point is a valid public key.
  #MBEDTLS_ERR_ECP_INVALID_KEY if the point is not
  a valid public key for the given curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_check_pubkey`](../../docs/core_catalog/bindings/crypto.lm2#L13389):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_check_pubkey(input_grp input_pt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It only checks that the point is non-zero, has
  valid coordinates and lies on the curve. It does not verify
  that it is indeed a multiple of `G.` This additional
  check is computationally more expensive, is not required
  by standards, and should not be necessary if the group
  used has a small cofactor. In particular, it is useless for
  the NIST groups which all have a cofactor of 1.

  Check that a point is valid as a public key

  note: This function uses bare components rather than an
  ::mbedtls_ecp_keypair structure, to ease use with other
  structures, such as ::mbedtls_ecdh_context or
  ::mbedtls_ecdsa_context.

  </details>

  **C implementation:** [ecp.c:2998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2998)

  Source: [ecp.c:2995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2995) · [ecp.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1102) · [LMX adapter: crypto.lm2:13378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_385c1d451f7a7063).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17427)

  This function copies the contents of point `Q` into point `P.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code for other kinds of failure.

  **Call shape [`mbedtls_ecp_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17427):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_copy(input_P input_Q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy the contents of a point

  </details>

  **C implementation:** [ecp.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-619)

  Source: [ecp.c:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-616) · [ecp.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-658) · [LMX adapter: crypto.lm2:17417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17417)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac5e65aff796b3b1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L10752)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_curve_info_from_grp_id`](../../docs/core_catalog/bindings/crypto.lm2#L10752):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_grp_id(input_grp_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the curve info for the internal identifier

  </details>

  **C implementation:** [ecp.c:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-430)

  Source: [ecp.c:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-427) · [ecp.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-556) · [LMX adapter: crypto.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d99abb5ae782f855).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10053)

  This function retrieves curve information from a human-readable name.

  **Result:** The associated curve information on success.
  NULL on failure.

  **Call shape [`mbedtls_ecp_curve_info_from_name`](../../docs/core_catalog/bindings/crypto.lm2#L10053):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_name(input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the curve info from the name

  </details>

  **C implementation:** [ecp.c:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-466)

  Source: [ecp.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-463) · [ecp.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-578) · [LMX adapter: crypto.lm2:10046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10046)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_153584442e40bbfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L24329)

  This function retrieves curve information from a TLS NamedCurve value.

  **Result:** The associated curve information on success.
  NULL on failure.

  **Call shape [`mbedtls_ecp_curve_info_from_tls_id`](../../docs/core_catalog/bindings/crypto.lm2#L24329):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_info_from_tls_id(input_tls_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the curve info from the TLS identifier

  </details>

  **C implementation:** [ecp.c:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-448)

  Source: [ecp.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-445) · [ecp.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-567) · [LMX adapter: crypto.lm2:24322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24322)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7dea69156f7471b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L22044)

  This function retrieves the information defined in mbedtls_ecp_curve_info() for all supported curves.

  **Result:** A statically allocated array. The last entry is 0.

  **Call shape [`mbedtls_ecp_curve_list`](../../docs/core_catalog/bindings/crypto.lm2#L22044):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_curve_list()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  List of supported curves and associated info

  note: This function returns information about all curves
  supported by the library. Some curves may not be
  supported for all algorithms. Call mbedtls_ecdh_can_do()
  or mbedtls_ecdsa_can_do() to check if a curve is
  supported for ECDH or ECDSA.

  </details>

  **C implementation:** [ecp.c:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-398)

  Source: [ecp.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-395) · [ecp.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-526) · [LMX adapter: crypto.lm2:22037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55036666b1311c95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L13622)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_export`](../../docs/core_catalog/bindings/crypto.lm2#L13622):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_export(input_key input_grp input_d input_Q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each of the output parameters can be a null pointer
  if you do not need that parameter.

  Export generic key-pair parameters.

  note: If the private key or the public key was not set in `key`,
  the corresponding output is unspecified. Future versions
  may return an error in that case.

  </details>

  **C implementation:** [ecp.c:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3413)

  Source: [ecp.c:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3410) · [ecp.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1474) · [LMX adapter: crypto.lm2:13605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_37548579c5b2134c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L11982)

  This function generates an ECP key.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_key`](../../docs/core_catalog/bindings/crypto.lm2#L11982):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_key(input_grp_id input_key input_f_rng input_p_rng)
  ```

  **C implementation:** [ecp.c:3160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3160)

  Source: [ecp.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1235) · [LMX adapter: crypto.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11968) · [ecp.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1248) · [LMX adapter: crypto.lm2:11968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11968)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac231216d808079a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L17216)

  This function generates an ECP keypair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L17216):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair(input_grp input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function uses bare components rather than an
  ::mbedtls_ecp_keypair structure to ease use with other
  structures, such as ::mbedtls_ecdh_context or
  ::mbedtls_ecdsa_context.

  </details>

  **C implementation:** [ecp.c:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3149)

  Source: [ecp.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1207) · [LMX adapter: crypto.lm2:17187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17187) · [ecp.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1230) · [LMX adapter: crypto.lm2:17187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e586bb0570a4e82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L17048)

  This function generates a keypair with a configurable base point.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_keypair_base`](../../docs/core_catalog/bindings/crypto.lm2#L17048):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_keypair_base(input_grp input_G input_d input_Q input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function uses bare components rather than an
  ::mbedtls_ecp_keypair structure to ease use with other
  structures, such as ::mbedtls_ecdh_context or
  ::mbedtls_ecdsa_context.

  </details>

  **C implementation:** [ecp.c:3132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3132)

  Source: [ecp.h:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1174) · [LMX adapter: crypto.lm2:17028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17028) · [ecp.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1201) · [LMX adapter: crypto.lm2:17028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eb58e547a7d25ae9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L13533)

  This function generates a private key.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX` error code
  on failure.

  **Call shape [`mbedtls_ecp_gen_privkey`](../../docs/core_catalog/bindings/crypto.lm2#L13533):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_gen_privkey(input_grp input_d input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` doesn't need a context argument.

  </details>

  **C implementation:** [ecp.c:3108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3108)

  Source: [ecp.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1154) · [LMX adapter: crypto.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13519) · [ecp.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1169) · [LMX adapter: crypto.lm2:13519](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13519)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_54fa5b2f8a1c3cf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22754)

  Get the type of a curve

  **Call shape [`mbedtls_ecp_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22754):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_get_type(input_grp)
  ```

  **C implementation:** [ecp.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-488)

  Source: [ecp.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-485) · [ecp.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-521) · [LMX adapter: crypto.lm2:22748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a4237da61dd98f33).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L22744)

  This function checks if domain parameter A of the curve is -3.

  **Result:** `1` if  A = -3 .
  `0` Otherwise.

  **Call shape [`mbedtls_ecp_group_a_is_minus_3`](../../docs/core_catalog/bindings/crypto.lm2#L22744):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_a_is_minus_3(input_grp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is only defined for short Weierstrass curves.
  It may not be included in builds without any short
  Weierstrass curve.

  </details>

  **Implementation in header:** [ecp.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1011) · [LMX adapter: crypto.lm2:22736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22736)

  Source: [ecp.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-996) · [LMX adapter: crypto.lm2:22736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22736) · [ecp.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1011) · [LMX adapter: crypto.lm2:22736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_311b81a8d51411cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17023)

  This function copies the contents of group `src` into group `dst.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_group_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17023):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_copy(input_dst input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy the contents of a group object

  </details>

  **C implementation:** [ecp.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-633)

  Source: [ecp.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-630) · [ecp.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-671) · [LMX adapter: crypto.lm2:17013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17013)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a267afd41c910b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L23526)

  This function frees the components of an ECP group.

  **Call shape [`mbedtls_ecp_group_free`](../../docs/core_catalog/bindings/crypto.lm2#L23526):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_free(input_grp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must point to an initialized ECP group.

  Unallocate (the components of) a group

  </details>

  **C implementation:** [ecp.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-573)

  Source: [ecp.c:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-570) · [ecp.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-621) · [LMX adapter: crypto.lm2:23520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9b456eeb8f9d74c).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L23532)

  This function initializes an ECP group context without loading any domain parameters.

  **Call shape [`mbedtls_ecp_group_init`](../../docs/core_catalog/bindings/crypto.lm2#L23532):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_init(input_grp)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize (the components of) a group

  note: After this function is called, domain parameters
  for various ECP groups can be loaded through the
  mbedtls_ecp_group_load() or mbedtls_ecp_tls_read_group()
  functions.

  </details>

  **C implementation:** [ecp.c:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-514)

  Source: [ecp.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-511) · [ecp.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-596) · [LMX adapter: crypto.lm2:23520](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_415c3aa9c7c2692f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L17008)

  This function sets up an ECP group context from a standardized set of domain parameters.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if `id` doesn't
  correspond to a known group.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_group_load`](../../docs/core_catalog/bindings/crypto.lm2#L17008):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_group_load(input_grp input_id)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a group using well-known domain parameters

  note: The index should be a value of the NamedCurve enum,
  as defined in  RFC-4492: Elliptic Curve Cryptography
  (ECC) Cipher Suites for Transport Layer Security (TLS) ,
  usually in the form of an `MBEDTLS_ECP_DP_XXX` macro.

  </details>

  **C implementation:** [ecp_curves.c:4754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp_curves.c&lang=en#line-4754)

  Source: [ecp_curves.c:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp_curves.c&lang=en#line-4751) · [ecp.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-845) · [LMX adapter: crypto.lm2:16998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f97e209b25d3559).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L22055)

  This function retrieves the list of internal group identifiers of all supported curves in the order of preference.

  **Result:** A statically allocated array,
  terminated with MBEDTLS_ECP_DP_NONE.

  **Call shape [`mbedtls_ecp_grp_id_list`](../../docs/core_catalog/bindings/crypto.lm2#L22055):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_grp_id_list()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  List of supported curves, group ID only

  note: This function returns information about all curves
  supported by the library. Some curves may not be
  supported for all algorithms. Call mbedtls_ecdh_can_do()
  or mbedtls_ecdsa_can_do() to check if a curve is
  supported for ECDH or ECDSA.

  </details>

  **C implementation:** [ecp.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-406)

  Source: [ecp.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-403) · [ecp.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-540) · [LMX adapter: crypto.lm2:22047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9b73a06cfe2548a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L23561)

  This function checks if a point is the point at infinity.

  **Result:** `1` if the point is zero.
  `0` if the point is non-zero.
  A negative error code on failure.

  **Call shape [`mbedtls_ecp_is_zero`](../../docs/core_catalog/bindings/crypto.lm2#L23561):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_is_zero(input_pt)
  ```

  <a id="worked-capi_f9de9a19508f4f61"></a>
  **LMX example · `mbedtls_ecp_is_zero`**

  Compare the result of `mbedtls_ecp_is_zero` with a reference value `expected` of the same type.

  ```lm2
  int: observed := crypto\mbedtls\mbedtls_ecp_is_zero(pt)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Tell if a point is zero

  </details>

  **C implementation:** [ecp.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-655)

  Source: [ecp.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-652) · [ecp.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-696) · [LMX adapter: crypto.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9de9a19508f4f61).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L17370)

  Calculate the public key from a private key in a key pair.

  **Result:** `0` on success. The key pair object can be used for
  operations that require the public key.
  An `MBEDTLS_ERR_ECP_XXX` or an `MBEDTLS_ERR_MPI_XXX`
  error code on calculation failure.

  **Call shape [`mbedtls_ecp_keypair_calc_public`](../../docs/core_catalog/bindings/crypto.lm2#L17370):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_calc_public(input_key input_f_rng input_p_rng)
  ```

  **C implementation:** [ecp.c:3395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3395)

  Source: [ecp.h:1445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1445) · [LMX adapter: crypto.lm2:17356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17356) · [ecp.h:1458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1458) · [LMX adapter: crypto.lm2:17356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17356)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6fae71d450cc8bdd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L23543)

  This function frees the components of a key pair.

  **Call shape [`mbedtls_ecp_keypair_free`](../../docs/core_catalog/bindings/crypto.lm2#L23543):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_free(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must point to an initialized ECP key pair.

  Unallocate (the components of) a key pair

  </details>

  **C implementation:** [ecp.c:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-605)

  Source: [ecp.c:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-602) · [ecp.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-630) · [LMX adapter: crypto.lm2:23537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ebb17a4c941fc86b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L22767)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_keypair_get_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L22767):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_get_group_id(input_key)
  ```

  **C implementation:** [ecp.c:3404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3404)

  Source: [ecp.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1462) · [LMX adapter: crypto.lm2:22759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22759) · [ecp.h:1471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1471) · [LMX adapter: crypto.lm2:22759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22759)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_65d78ebfddb67f57).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L23549)

  This function initializes a key pair as an invalid one.

  **Call shape [`mbedtls_ecp_keypair_init`](../../docs/core_catalog/bindings/crypto.lm2#L23549):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_keypair_init(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize (the components of) a key pair

  </details>

  **C implementation:** [ecp.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-536)

  Source: [ecp.c:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-533) · [ecp.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-607) · [LMX adapter: crypto.lm2:23537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23537)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_59452823e06fad5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L17129)

  This function performs a scalar multiplication of a point by an integer: `R` = `m` * `P.`

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` is not a valid private
  key, or `P` is not a valid public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_mul`](../../docs/core_catalog/bindings/crypto.lm2#L17129):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul(input_grp input_R input_m input_P input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not thread-safe to use same group in multiple threads.

  f_rng to randomize some intermediate results.

  note: To prevent timing attacks, this function
  executes the exact same sequence of base-field
  operations for any valid `m.` It avoids any if-branch or
  array index depending on the value of `m.` It also uses

  </details>

  **C implementation:** [ecp.c:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2683)

  Source: [ecp.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-927) · [LMX adapter: crypto.lm2:17108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17108) · [ecp.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-956) · [LMX adapter: crypto.lm2:17108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_68954d79a98955b0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17077)

  This function performs multiplication of a point by an integer: `R` = `m` * `P` in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` is not a valid private
  key, or `P` is not a valid public key.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_mul_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17077):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_mul_restartable(input_grp input_R input_m input_P input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: mbedtls_ecp_mul()

  note: This function does the same as `mbedtls_ecp_mul`(), but
  it can return early and restart according to the limit set
  with `mbedtls_ecp_set_max_ops`() to reduce blocking.

  </details>

  **C implementation:** [ecp.c:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2668)

  Source: [ecp.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-960) · [LMX adapter: crypto.lm2:17053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17053) · [ecp.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-990) · [LMX adapter: crypto.lm2:17053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aa8bbc0fdb333eec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L17103)

  This function performs multiplication and addition of two points by integers: `R` = `m` * `P` + `n` * `Q`

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY if `m` or `n` are not
  valid private keys, or `P` or `Q` are not valid public
  keys.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if `grp` does not
  designate a short Weierstrass curve.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_muladd`](../../docs/core_catalog/bindings/crypto.lm2#L17103):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd(input_grp input_R input_m input_P input_n input_Q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not thread-safe to use same group in multiple threads.

  Linear combination
  NOT constant-time

  note: In contrast to mbedtls_ecp_mul(), this function does not
  guarantee a constant execution flow and timing.

  note: This function is only defined for short Weierstrass curves.
  It may not be included in builds without any short
  Weierstrass curve.

  </details>

  **C implementation:** [ecp.c:2875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2875)

  Source: [ecp.c:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2871) · [ecp.h:1016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1016) · [LMX adapter: crypto.lm2:17082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17082)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c9782ed728d33098).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17159)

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

  **Call shape [`mbedtls_ecp_muladd_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17159):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_muladd_restartable(input_grp input_R input_m input_P input_n input_Q input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Restartable linear combination
  NOT constant-time

  see: `mbedtls_ecp_muladd`()

  note: This function works the same as `mbedtls_ecp_muladd`(),
  but it can return early and restart according to the limit
  set with `mbedtls_ecp_set_max_ops`() to reduce blocking.

  note: This function is only defined for short Weierstrass curves.
  It may not be included in builds without any short
  Weierstrass curve.

  </details>

  **C implementation:** [ecp.c:2771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2771)

  Source: [ecp.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-2767) · [ecp.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1055) · [LMX adapter: crypto.lm2:17134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_928b7f5ff8a5415c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L22781)

  This function compares two points.

  **Result:** `0` if the points are equal.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the points are not equal.

  **Call shape [`mbedtls_ecp_point_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L22781):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_cmp(input_P input_Q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare two points lazily

  note: This assumes that the points are normalized. Otherwise,
  they may compare as "not equal" even if they are.

  </details>

  **C implementation:** [ecp.c:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-663)

  Source: [ecp.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-660) · [ecp.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-707) · [LMX adapter: crypto.lm2:22772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6f7c6a793af17ce2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L23578)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_point_free`](../../docs/core_catalog/bindings/crypto.lm2#L23578):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_free(input_pt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unallocate (the components of) a point

  </details>

  **C implementation:** [ecp.c:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-546)

  Source: [ecp.c:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-543) · [ecp.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-614) · [LMX adapter: crypto.lm2:23573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2946f2d8f35d5a62).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L23584)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_point_init`](../../docs/core_catalog/bindings/crypto.lm2#L23584):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_init(input_pt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize (the components of) a point

  </details>

  **C implementation:** [ecp.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-504)

  Source: [ecp.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-501) · [ecp.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-589) · [LMX adapter: crypto.lm2:23573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f888b1fdf3054141).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13498)

  This function imports a point from unsigned binary data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the input is invalid.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the import for the
  given group is not implemented.

  **Call shape [`mbedtls_ecp_point_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13498):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_binary(input_grp input_P input_buf input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Import a point from unsigned binary data (SEC1 2.3.4 and RFC7748)

  note: This function does not check that the point actually
  belongs to the given group, see mbedtls_ecp_check_pubkey()
  for that.

  note: For compressed points, see #MBEDTLS_ECP_PF_COMPRESSED for
  limitations.

  </details>

  **C implementation:** [ecp.c:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-771)

  Source: [ecp.c:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-768) · [ecp.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-767) · [LMX adapter: crypto.lm2:13482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_779325a215395ebd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L17412)

  This function imports a non-zero point from two ASCII strings.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_MPI_XXX` error code on failure.

  **Call shape [`mbedtls_ecp_point_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L17412):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_read_string(input_P input_radix input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Import a non-zero point from ASCII strings

  </details>

  **C implementation:** [ecp.c:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-678)

  Source: [ecp.c:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-675) · [ecp.h:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-722) · [LMX adapter: crypto.lm2:17399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1163f5ae0dda74bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13416)

  This function exports a point into unsigned binary data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the output buffer
  is too small to hold the point.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the point format
  or the export for the given group is not implemented.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_point_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13416):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_point_write_binary(input_grp input_P input_format input_olen input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Export a point into unsigned binary data (SEC1 2.3.3 and RFC7748)

  </details>

  **C implementation:** [ecp.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-693)

  Source: [ecp.c:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-690) · [ecp.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-737) · [LMX adapter: crypto.lm2:13394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13394)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d9174f5bcac12ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L11941)

  This function reads an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_INVALID_KEY error if the key is
  invalid.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the operation for
  the group is not implemented.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_read_key`](../../docs/core_catalog/bindings/crypto.lm2#L11941):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_read_key(input_grp_id input_key input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read a private key.

  note: This function does not set the public key in the
  key pair object. Without a public key, the key pair object
  cannot be used with operations that require the public key.
  Call mbedtls_ecp_keypair_calc_public() to set the public
  key from the private key. Alternatively, you can call
  mbedtls_ecp_set_public_key() to set the public key part,
  and then optionally mbedtls_ecp_check_pub_priv() to check
  that the private and public parts are consistent.

  note: If a public key has already been set in the key pair
  object, this function does not check that it is consistent
  with the private key. Call mbedtls_ecp_check_pub_priv()
  after setting both the public key and the private key
  to make that check.

  </details>

  **C implementation:** [ecp.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3196)

  Source: [ecp.c:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3193) · [ecp.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1284) · [LMX adapter: crypto.lm2:11925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11925)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_036d0a4581c28da5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23595)

  Free the components of a restart context.

  **Call shape [`mbedtls_ecp_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23595):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, it must point to an initialized restart context.

  Free the components of a restart context

  </details>

  **C implementation:** [ecp.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-230)

  Source: [ecp.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-227) · [ecp.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-648) · [LMX adapter: crypto.lm2:23589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4c9d31a9db018b8e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23601)

  Initialize a restart context.

  **Call shape [`mbedtls_ecp_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23601):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize a restart context

  </details>

  **C implementation:** [ecp.c:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-219)

  Source: [ecp.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-216) · [ecp.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-640) · [LMX adapter: crypto.lm2:23589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23589)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cea12488874123f4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L21921)

  Check if restart is enabled (max_ops != 0)

  **Result:** `0` if `max_ops` == 0 (restart disabled)
  `1` otherwise (restart enabled)

  **Call shape [`mbedtls_ecp_restart_is_enabled`](../../docs/core_catalog/bindings/crypto.lm2#L21921):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_restart_is_enabled()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Check if restart is enabled

  </details>

  **C implementation:** [ecp.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-118)

  Source: [ecp.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-115) · [ecp.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-512) · [LMX adapter: crypto.lm2:21914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21914)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e2939d27bed53d53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10221)

  The ECP checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ecp_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10221):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [ecp.c:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3548)

  Source: [ecp.c:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3545) · [ecp.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1503) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_09db9424730871e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24317)

  Set the maximum number of basic operations done in a row.

  **Call shape [`mbedtls_ecp_set_max_ops`](../../docs/core_catalog/bindings/crypto.lm2#L24317):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_max_ops(input_max_ops)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If more operations are needed to complete a computation,
  #MBEDTLS_ERR_ECP_IN_PROGRESS will be returned by the
  function performing the computation. It is then the
  caller's responsibility to either call again with the same
  parameters until it returns 0 or an error code; or to free
  the restart context if the operation is to be aborted.

  It is strictly required that all input parameters and the
  restart context be the same on successive calls for the
  same operation, but output parameters need not be the
  same; they must not be used until the function finally
  returns 0.

  This only applies to functions whose documentation
  mentions they may return #MBEDTLS_ERR_ECP_IN_PROGRESS (or
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS for functions in the
  SSL module). For functions that accept a "restart context"
  argument, passing NULL disables restart and makes the
  function equivalent to the function with the same name
  with `_restartable` removed. For functions in the ECDH
  module, restart is disabled unless the function accepts
  an "ECDH context" argument and
  mbedtls_ecdh_enable_restart() was previously called on
  that context. For function in the SSL module, restart is
  only enabled for specific sides and key exchanges
  (currently only for clients and ECDHE-ECDSA).

  MBEDTLS_ECP_WINDOW_SIZE.  As an indication, here is the
  lowest effective value for various curves and values of
  that parameter (w for short):
  w=6     w=5     w=4     w=3     w=2
  P-256   208     208     160     136     124
  P-384   682     416     320     272     248
  P-521  1364     832     640     544     496

  Set ecp_max_ops

  warning: Using the PSA interruptible interfaces with keys in local
  storage and no accelerator driver will also call this
  function to set the values specified via those interfaces,
  overwriting values previously set. Care should be taken if
  mixing these two interfaces.

  note: A "basic operation" is defined as a rough equivalent of a
  multiplication in GF(p) for the NIST P-256 curve.
  As an indication, with default settings, a scalar
  multiplication (full run of `mbedtls_ecp_mul`()) is:
  - about 3300 basic operations for P-256
  - about 9400 basic operations for P-384

  note: Very low values are not always respected: sometimes
  functions need to block for a minimum number of
  operations, and will do so even if max_ops is set to a
  lower value.  That minimum depends on the curve size, and
  can be made lower by decreasing the value of
  note: This setting is currently ignored by Curve25519.

  </details>

  **C implementation:** [ecp.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-110)

  Source: [ecp.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-107) · [ecp.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-447) · [LMX adapter: crypto.lm2:24311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24311)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_53b00dc6b21c7ae9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11963)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_set_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L11963):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_public_key(input_grp_id input_key input_Q)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function does not check that the point actually
  belongs to the given group. Call mbedtls_ecp_check_pubkey()
  on `Q` before calling this function to check that.

  note: This function does not check that the public key matches
  the private key that is already in `key`, if any.
  To check the consistency of the resulting key pair object,
  call mbedtls_ecp_check_pub_priv() after setting both
  the public key and the private key.

  </details>

  **C implementation:** [ecp.c:3172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3172)

  Source: [ecp.h:1252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1252) · [LMX adapter: crypto.lm2:11946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11946) · [ecp.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1280) · [LMX adapter: crypto.lm2:11946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11946)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b09d0dae692de071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L23569)

  This function sets a point to the point at infinity.

  **Result:** `0` on success.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED on memory-allocation failure.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_set_zero`](../../docs/core_catalog/bindings/crypto.lm2#L23569):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_set_zero(input_pt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set point to zero

  </details>

  **C implementation:** [ecp.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-641)

  Source: [ecp.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-638) · [ecp.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-685) · [LMX adapter: crypto.lm2:23554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a1bcd10ef50f846).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L16922)

  This function sets up an ECP group context from a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the group is not
  recognized.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_read_group`](../../docs/core_catalog/bindings/crypto.lm2#L16922):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group(input_grp input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a group from an ECParameters record (RFC 4492)

  note: The read pointer `buf` is updated to point right after
  the ECParameters record on exit.

  </details>

  **C implementation:** [ecp.c:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-913)

  Source: [ecp.c:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-910) · [ecp.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-864) · [LMX adapter: crypto.lm2:16909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16909)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_32f7543033ee379b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L16993)

  This function extracts an elliptic curve group ID from a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.
  #MBEDTLS_ERR_ECP_FEATURE_UNAVAILABLE if the group is not
  recognized.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_read_group_id`](../../docs/core_catalog/bindings/crypto.lm2#L16993):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_group_id(input_grp input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read a group id from an ECParameters record (RFC 4492) and convert it to
  mbedtls_ecp_group_id.

  note: The read pointer `buf` is updated to point right after
  the ECParameters record on exit.

  </details>

  **C implementation:** [ecp.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-929)

  Source: [ecp.c:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-925) · [ecp.h:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-884) · [LMX adapter: crypto.lm2:16979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16979)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_80997a041782b4ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L13477)

  This function imports a point from a TLS ECPoint record.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_MPI_XXX` error code on initialization
  failure.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if input is invalid.

  **Call shape [`mbedtls_ecp_tls_read_point`](../../docs/core_catalog/bindings/crypto.lm2#L13477):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_read_point(input_grp input_pt input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Import a point from a TLS ECPoint record (RFC 4492)
  struct {
  opaque point <1..2^8-1>;
  } ECPoint;

  note: On function return, `*buf` is updated to point immediately
  after the ECPoint record.

  </details>

  **C implementation:** [ecp.c:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-846)

  Source: [ecp.c:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-840) · [ecp.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-796) · [LMX adapter: crypto.lm2:13462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13462)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2b183f04ff05328e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L13553)

  This function exports an elliptic curve as a TLS ECParameters record as defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the output
  buffer is too small to hold the exported group.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_write_group`](../../docs/core_catalog/bindings/crypto.lm2#L13553):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_group(input_grp input_olen input_buf input_blen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write the ECParameters record corresponding to a group (RFC 4492)

  </details>

  **C implementation:** [ecp.c:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-966)

  Source: [ecp.c:963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-963) · [ecp.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-905) · [LMX adapter: crypto.lm2:13538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d10d223c023c8899).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L13441)

  This function exports a point as a TLS ECPoint record defined in RFC 4492, Section 5.4.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if the input is invalid.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the target buffer
  is too small to hold the exported point.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ecp_tls_write_point`](../../docs/core_catalog/bindings/crypto.lm2#L13441):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_tls_write_point(input_grp input_pt input_format input_olen input_buf input_blen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Export a point as a TLS ECPoint record (RFC 4492)
  struct {
  opaque point <1..2^8-1>;
  } ECPoint;

  </details>

  **C implementation:** [ecp.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-879)

  Source: [ecp.c:873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-873) · [ecp.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-818) · [LMX adapter: crypto.lm2:13420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_292970cac4b0d0d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L17394)

  This function exports an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL or
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the `key`
  representation is larger than the available space in `buf.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_write_key`](../../docs/core_catalog/bindings/crypto.lm2#L17394):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key(input_key input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a private key.

  deprecated: Note that although this function accepts an output
  buffer that is smaller or larger than the key, most key
  import interfaces require the output to have exactly
  key's nominal length. It is generally simplest to
  pass the key's nominal length as `buflen`, after
  checking that the output buffer is large enough.
  See the description of the `buflen` parameter for
  how to calculate the nominal length.
  To avoid this difficulty, use mbedtls_ecp_write_key_ext()
  instead.
  mbedtls_ecp_write_key() is deprecated and will be
  removed in a future version of the library.

  note: If the private key was not set in `key`,
  the output is unspecified. Future versions
  may return an error in that case.

  </details>

  **C implementation:** [ecp.c:3277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3277)

  Source: [ecp.c:3273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3273) · [ecp.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1321) · [LMX adapter: crypto.lm2:17375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3564a9b0b6f64d21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13643)

  This function exports an elliptic curve private key.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BUFFER_TOO_SMALL if the `key`
  representation is larger than the available space in `buf.`
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if no private key is
  set in `key.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_ecp_write_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13643):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_key_ext(input_key input_olen input_buf input_buflen)
  ```

  **C implementation:** [ecp.c:3309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3309)

  Source: [ecp.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1369) · [LMX adapter: crypto.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13627) · [ecp.h:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1388) · [LMX adapter: crypto.lm2:13627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13627)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_943c031142efc9fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13577)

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

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecp_write_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13577):**

  ```lm2
  crypto\mbedtls\mbedtls_ecp_write_public_key(input_key input_format input_olen input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a public key.

  note: If the public key was not set in `key`,
  the output is unspecified. Future versions
  may return an error in that case.

  </details>

  **C implementation:** [ecp.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3344)

  Source: [ecp.c:3341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecp.c&lang=en#line-3341) · [ecp.h:1391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecp.h&lang=en#line-1391) · [LMX adapter: crypto.lm2:13558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13558)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8eeaa04b189036c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
