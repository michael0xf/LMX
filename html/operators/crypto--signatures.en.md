# Digital signatures

Digital signatures — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A private key creates a signature and a public key verifies it. Detached variants pass the signature separately from the message. Point and scalar operations are separate families used as building blocks of cryptographic algorithms.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_monocypher.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L25774) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-signatures"></a>
## Digital signatures

### Ed25519 points and scalars

These operations perform group arithmetic and validate element representations.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub reads encoded points p/q and writes r; from_hash/from_uniform maps h to a point. Bytes/hashbytes/uniformbytes return the sizes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar operations use 32-byte scalars. Reduce reads 64 bytes and writes 32; random creates a scalar, while complement/invert/negate writes a separate result. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4034)

  **Call shape [`crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L4034):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_add(input_r input_p input_q)
  ```

  **C implementation:** [core_ed25519.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-26)

  Source: [crypto_core_ed25519.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-36) · [LMX adapter: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1edd54cdf12b2223).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7110)

  **Call shape [`crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7110):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_bytes()
  ```

  **C implementation:** [core_ed25519.c:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-200)

  Source: [crypto_core_ed25519.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-13) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e7670a67d0de050).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3807)

  LCOV_EXCL_START

  **Call shape [`crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3807):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_hash(input_p input_h)
  ```

  **C implementation:** [core_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-75)

  Source: [core_ed25519.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-73) · [crypto_core_ed25519.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-54) · [LMX adapter: crypto.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3799)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e339f142f3fe12b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L3831)

  Removal notice: this function is undocumented and has been marked as deprecated since 2019. It will be removed. Bindings should not refer to it.

  **Call shape [`crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L3831):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_uniform(input_p input_r)
  ```

  **C implementation:** [core_ed25519.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-66)

  Source: [crypto_core_ed25519.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-45) · [LMX adapter: crypto.lm2:3822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3822) · [crypto_core_ed25519.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-50) · [LMX adapter: crypto.lm2:3822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3822)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9566338db6c46a1d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7115)

  **Call shape [`crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7115):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_hashbytes()
  ```

  **C implementation:** [core_ed25519.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-218)

  Source: [crypto_core_ed25519.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32908c08ebb373fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2173)

  **Call shape [`crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L2173):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_is_valid_point(input_p)
  ```

  <a id="worked-capi_28b967732bb4b42f"></a>
  **LMX example · `crypto_core_ed25519_is_valid_point`**

  Record the answer from `crypto_core_ed25519_is_valid_point` and count true results.

  ```lm2
  int: matches := 0
  int: flag := crypto\libsodium\crypto_core_ed25519_is_valid_point(p)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **C implementation:** [core_ed25519.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-11)

  Source: [crypto_core_ed25519.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-32) · [LMX adapter: crypto.lm2:2168](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2168)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_28b967732bb4b42f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7120)

  **Call shape [`crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7120):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
  ```

  **C implementation:** [core_ed25519.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-206)

  Source: [crypto_core_ed25519.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b9cb3e7a9eaa5191).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8590)

  LCOV_EXCL_STOP

  **Call shape [`crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L8590):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_random(input_p)
  ```

  **C implementation:** [core_ed25519.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-84)

  Source: [core_ed25519.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-81) · [crypto_core_ed25519.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-58) · [LMX adapter: crypto.lm2:8585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8585)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8985f5e5fc4263ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4081)

  **Call shape [`crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L4081):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_add(input_z input_x input_y)
  ```

  **C implementation:** [core_ed25519.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-156)

  Source: [crypto_core_ed25519.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-78) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa38461222462ad6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3751)

  **Call shape [`crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3751):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_complement(input_comp input_s)
  ```

  **C implementation:** [core_ed25519.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-136)

  Source: [crypto_core_ed25519.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-74) · [LMX adapter: crypto.lm2:3745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3745)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4ce162dd678d5ff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3883)

  **Call shape [`crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3883):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_invert(input_recip input_s)
  ```

  **C implementation:** [core_ed25519.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-103)

  Source: [crypto_core_ed25519.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-66) · [LMX adapter: crypto.lm2:3876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_76421f214fef5522).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4088)

  **Call shape [`crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L4088):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_mul(input_z input_x input_y)
  ```

  **C implementation:** [core_ed25519.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-181)

  Source: [crypto_core_ed25519.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-88) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6cf363b04ce9f88d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3789)

  **Call shape [`crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3789):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_negate(input_neg input_s)
  ```

  **C implementation:** [core_ed25519.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-118)

  Source: [crypto_core_ed25519.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-70) · [LMX adapter: crypto.lm2:3783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3783)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_efd1119ea003e1cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8657)

  **Call shape [`crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L8657):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_random(input_r)
  ```

  **C implementation:** [core_ed25519.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-93)

  Source: [crypto_core_ed25519.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-62) · [LMX adapter: crypto.lm2:8653](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8653)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_defca0679ddc5cc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3900)

  The interval `s` is sampled from should be at least 317 bits to ensure almost uniformity of `r` over `L`.

  **Call shape [`crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3900):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_reduce(input_r input_s)
  ```

  **C implementation:** [core_ed25519.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-188)

  Source: [crypto_core_ed25519.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-92) · [LMX adapter: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3893) · [crypto_core_ed25519.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-97) · [LMX adapter: crypto.lm2:3893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00db3485b0d7759e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4095)

  **Call shape [`crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4095):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_sub(input_z input_x input_y)
  ```

  **C implementation:** [core_ed25519.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-171)

  Source: [crypto_core_ed25519.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-83) · [LMX adapter: crypto.lm2:4073](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4073)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a67842aa64e5e04b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7125)

  **Call shape [`crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7125):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalarbytes()
  ```

  **C implementation:** [core_ed25519.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-224)

  Source: [crypto_core_ed25519.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_68eab4eb1d113d81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4041)

  **Call shape [`crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L4041):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_sub(input_r input_p input_q)
  ```

  **C implementation:** [core_ed25519.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-46)

  Source: [crypto_core_ed25519.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-41) · [LMX adapter: crypto.lm2:4025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_067129486c90a05a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130)

  **Call shape [`crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7130):**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_uniformbytes()
  ```

  **C implementation:** [core_ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fed25519%2Fcore_ed25519.c&lang=en#line-212)

  Source: [crypto_core_ed25519.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_ed25519.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_373b222e083552bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Ed25519 and EdDSA signatures

Key preparation, signing and verification use a matching variant and message format.

| Arguments | Purpose and use |
| --- | --- |
| `secret_key`, `sk`, `public_key`, `pk`, `seed` | Keypair writes secret key[64] and public key[32] from seed[32]. Sign takes the secret key, while check/verify takes the public key. |
| `message`, `message_size`, `m`, `mlen`, `message_hash`, `state` | The ordinary form reads message bytes; Monocypher ph form takes a 64-byte prehash. Incremental libsodium ph form stores hashing in state. |
| `signature`, `sig`, `siglen_p`, `sm`, `smlen_p`, `smlen`, `mlen_p` | A detached signature is 64 bytes; signed-message form combines signature and message. Sign writes the result, while open recovers m and its length. |
| `h_ram`, `r`, `a`, `b`, `c`, `reduced`, `expanded`, `point`, `scalar`, `in`, `out` | Low-level EdDSA operations work with points and scalars. Reduce maps expanded[64] to reduced[32]; mul_add computes r = a × b + c for 32-byte scalars. |
| `x25519`, `eddsa`, `curve25519_pk`, `ed25519_pk`, `curve25519_sk`, `ed25519_sk` | Conversion takes a source-scheme key and writes the target representation; public/private forms use different functions. |

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L25934)

  **Call shape [`crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L25934):**

  ```lm2
  crypto\monocypher\crypto_ed25519_check(input_signature input_public_key input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-475)

  Source: [monocypher-ed25519.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-124) · [LMX adapter: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_6149a30314b9161b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:124 (monocypher: crypto_ed25519_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-124) · [LMX adapter: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26687)

  **Call shape [`crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26687):**

  ```lm2
  crypto\monocypher\crypto_ed25519_key_pair(input_secret_key input_public_key input_seed)
  ```

  **C implementation:** [monocypher-ed25519.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-417)

  Source: [monocypher-ed25519.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-118) · [LMX adapter: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4b0dd7136ba9083e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:118 (monocypher: crypto_ed25519_key_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-118) · [LMX adapter: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L25903)

  **Call shape [`crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L25903):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_check(input_signature input_public_key input_message_hash)
  ```

  **C implementation:** [monocypher-ed25519.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-492)

  Source: [monocypher-ed25519.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-132) · [LMX adapter: crypto.lm2:25893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25893)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a78da4aa22380e2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:132 (monocypher: crypto_ed25519_ph_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-132) · [LMX adapter: crypto.lm2:25893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25893)

- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26642)

  Pre-hash variants

  **Call shape [`crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26642):**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_sign(input_signature input_secret_key input_message_hash)
  ```

  **C implementation:** [monocypher-ed25519.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-485)

  Source: [monocypher-ed25519.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-128) · [LMX adapter: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632) · [monocypher-ed25519.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a587bd3d7d067776).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:129 (monocypher: crypto_ed25519_ph_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-129) · [LMX adapter: crypto.lm2:26632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26632)

- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26619)

  **Call shape [`crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26619):**

  ```lm2
  crypto\monocypher\crypto_ed25519_sign(input_signature input_secret_key input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-469)

  Source: [monocypher-ed25519.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-121) · [LMX adapter: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_01844052d53afd94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:121 (monocypher: crypto_ed25519_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-121) · [LMX adapter: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L25942)

  **Call shape [`crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L25942):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check(input_signature input_public_key input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2363)

  Source: [monocypher.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-225) · [LMX adapter: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b2fea0e053aea5d6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:225 (monocypher: crypto_eddsa_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-225) · [LMX adapter: crypto.lm2:25923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25923)

  <a id="scenario-monocypher-signed-message"></a>
  **Verify a signature and detect a changed message**

  Derive a Monocypher EdDSA key pair from a fixed seed and sign the four bytes “pay:”. Verification uses only the public key.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/crypto.lm2"

  MonocypherSignedMessage:
      return: int
      run:
          [32]uint8_t: seed
          [64]uint8_t: secret
          [32]uint8_t: publicKey
          [64]uint8_t: signature
          []uint8_t: message := [112 97 121 58]
          size_t: i := 0
          while: i < 32
              seed[i] := i + 7
              i += 1
          crypto\crypto_eddsa_key_pair(@secret[0] @publicKey[0] @seed[0])
          crypto\crypto_eddsa_sign(@signature[0] @secret[0] @message[0] 4)
          int: ok := crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
          message[0] ^= 1
          if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
              ok := 0
          message[0] ^= 1
          signature[12] ^= 1
          if: crypto\crypto_eddsa_check(@signature[0] @publicKey[0] @message[0] 4) = 0
              ok := 0
          crypto\crypto_wipe(@secret[0] 64)
          crypto\crypto_wipe(@seed[0] 32)
          if: ok = 0
              return: 1
          Standard\puts("monocypher-signed-message: ok")
          return: 0
  ```

  The original message is accepted; changing either the message or signature is rejected. Wipe the temporary secret-key buffer afterwards.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmonocypher-signed-message.lm3&lang=en&ref=main#line-1)

- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L25918)

  **Call shape [`crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L25918):**

  ```lm2
  crypto\monocypher\crypto_eddsa_check_equation(input_signature input_public_key input_h_ram)
  ```

  **C implementation:** [monocypher.c:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2000)

  Source: [monocypher.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-240) · [LMX adapter: crypto.lm2:25908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25908)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_dae24583143a317a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:240 (monocypher: crypto_eddsa_check_equation)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-240) · [LMX adapter: crypto.lm2:25908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-25908)

- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26694)

  **Call shape [`crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L26694):**

  ```lm2
  crypto\monocypher\crypto_eddsa_key_pair(input_secret_key input_public_key input_seed)
  ```

  **C implementation:** [monocypher.c:2248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2248)

  Source: [monocypher.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-219) · [LMX adapter: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8b14b575f514e503).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:219 (monocypher: crypto_eddsa_key_pair)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-219) · [LMX adapter: crypto.lm2:26679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26679)

- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L26563)

  **Call shape [`crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L26563):**

  ```lm2
  crypto\monocypher\crypto_eddsa_mul_add(input_r input_a input_b input_c)
  ```

  **C implementation:** [monocypher.c:1699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1699)

  Source: [monocypher.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-235) · [LMX adapter: crypto.lm2:26553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26553)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_00f4586875e3d90b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:235 (monocypher: crypto_eddsa_mul_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-235) · [LMX adapter: crypto.lm2:26553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26553)

- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L26604)

  **Call shape [`crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L26604):**

  ```lm2
  crypto\monocypher\crypto_eddsa_reduce(input_reduced input_expanded)
  ```

  **C implementation:** [monocypher.c:1690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1690)

  Source: [monocypher.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-234) · [LMX adapter: crypto.lm2:26598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26598)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4be0922f97fad5d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:234 (monocypher: crypto_eddsa_reduce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-234) · [LMX adapter: crypto.lm2:26598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26598)

- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L26499)

  **Call shape [`crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L26499):**

  ```lm2
  crypto\monocypher\crypto_eddsa_scalarbase(input_point input_scalar)
  ```

  **C implementation:** [monocypher.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2240)

  Source: [monocypher.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-239) · [LMX adapter: crypto.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26492)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b08c4fc83c8e243d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:239 (monocypher: crypto_eddsa_scalarbase)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-239) · [LMX adapter: crypto.lm2:26492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26492)

- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26627)

  **Call shape [`crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L26627):**

  ```lm2
  crypto\monocypher\crypto_eddsa_sign(input_signature input_secret_key input_message input_message_size)
  ```

  **C implementation:** [monocypher.c:2335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2335)

  Source: [monocypher.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-222) · [LMX adapter: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b38ee4947a17e7c4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:222 (monocypher: crypto_eddsa_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-222) · [LMX adapter: crypto.lm2:26609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26609)

- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26521)

  Conversion to X25519

  **Call shape [`crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L26521):**

  ```lm2
  crypto\monocypher\crypto_eddsa_to_x25519(input_x25519 input_eddsa)
  ```

  **C implementation:** [monocypher.c:2374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2374)

  Source: [monocypher.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-229) · [LMX adapter: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514) · [monocypher.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-230) · [LMX adapter: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1a96c4d4019746d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:230 (monocypher: crypto_eddsa_to_x25519)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-230) · [LMX adapter: crypto.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26514)

- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L26471)

  EdDSA building blocks

  **Call shape [`crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L26471):**

  ```lm2
  crypto\monocypher\crypto_eddsa_trim_scalar(input_out input_in)
  ```

  **C implementation:** [monocypher.c:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-1501)

  Source: [monocypher.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-232) · [LMX adapter: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464) · [monocypher.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-233) · [LMX adapter: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_afb124e58d90502c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:233 (monocypher: crypto_eddsa_trim_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-233) · [LMX adapter: crypto.lm2:26464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26464)

- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L5604)

  **Call shape [`crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L5604):**

  ```lm2
  crypto\libsodium\crypto_sign(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **C implementation:** [crypto_sign.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-60)

  Source: [crypto_sign.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-62) · [LMX adapter: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf6466e23bdff68b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8139)

  **Call shape [`crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8139):**

  ```lm2
  crypto\libsodium\crypto_sign_bytes()
  ```

  <a id="worked-capi_8a501c1cdc87c9eb"></a>
  **LMX example · `crypto_sign_bytes`**

  How much space does a hexadecimal display of `crypto_sign_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_sign_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_sign.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-11)

  Source: [crypto_sign.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-30) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a501c1cdc87c9eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578)

  **Call shape [`crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5578):**

  ```lm2
  crypto\libsodium\crypto_sign_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  **C implementation:** [crypto_sign.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-76)

  Source: [crypto_sign.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-73) · [LMX adapter: crypto.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_62635e0dd688d303).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L5613)

  **Call shape [`crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L5613):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **C implementation:** [sign.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=en#line-105)

  Source: [crypto_sign_ed25519.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-43) · [LMX adapter: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_afb45f8c4158ed9d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8144)

  **Call shape [`crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L8144):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_bytes()
  ```

  **C implementation:** [sign_ed25519.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-15)

  Source: [crypto_sign_ed25519.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-24) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_794507d2d698b7fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5587)

  **Call shape [`crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L5587):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_detached(input_sig input_siglen_p input_m input_mlen input_sk)
  ```

  **C implementation:** [sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fsign.c&lang=en#line-97)

  Source: [crypto_sign_ed25519.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-55) · [LMX adapter: crypto.lm2:5565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4242ee3164ed2ec).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8636)

  **Call shape [`crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8636):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_keypair(input_pk input_sk)
  ```

  **C implementation:** [keypair.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=en#line-33)

  Source: [crypto_sign_ed25519.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-70) · [LMX adapter: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_453ab15a2dc30db0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8149)

  **Call shape [`crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8149):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
  ```

  **C implementation:** [sign_ed25519.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-39)

  Source: [crypto_sign_ed25519.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-40) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b60dd59bd05c47fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5543)

  **Call shape [`crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L5543):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **C implementation:** [open.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=en#line-69)

  Source: [crypto_sign_ed25519.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-49) · [LMX adapter: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98819c66a57a5d7d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3768)

  **Call shape [`crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3768):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(input_curve25519_pk input_ed25519_pk)
  ```

  **C implementation:** [keypair.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=en#line-46)

  Source: [crypto_sign_ed25519.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-79) · [LMX adapter: crypto.lm2:3761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3761)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67897461798d4aa7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8154)

  **Call shape [`crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8154):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_publickeybytes()
  ```

  **C implementation:** [sign_ed25519.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-27)

  Source: [crypto_sign_ed25519.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-32) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f65d935006711180).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8159)

  **Call shape [`crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8159):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
  ```

  **C implementation:** [sign_ed25519.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-33)

  Source: [crypto_sign_ed25519.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ff03864e6c86360f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4993)

  **Call shape [`crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4993):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [keypair.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=en#line-13)

  Source: [crypto_sign_ed25519.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-74) · [LMX adapter: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a66c83e5362cc0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8164)

  **Call shape [`crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8164):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seedbytes()
  ```

  **C implementation:** [sign_ed25519.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-21)

  Source: [crypto_sign_ed25519.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-28) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d2a5d48b54ba8861).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3779)

  **Call shape [`crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3779):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(input_curve25519_sk input_ed25519_sk)
  ```

  **C implementation:** [keypair.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fkeypair.c&lang=en#line-71)

  Source: [crypto_sign_ed25519.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-84) · [LMX adapter: crypto.lm2:3772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56d8d936ef8e13f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L3818)

  **Call shape [`crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L3818):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_pk(input_pk input_sk)
  ```

  **C implementation:** [sign_ed25519.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-53)

  Source: [crypto_sign_ed25519.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-94) · [LMX adapter: crypto.lm2:3811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3811)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d0425c29ebd86f96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L3918)

  **Call shape [`crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L3918):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_seed(input_seed input_sk)
  ```

  **C implementation:** [sign_ed25519.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-45)

  Source: [crypto_sign_ed25519.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-89) · [LMX adapter: crypto.lm2:3911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3911)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_18ded24660b15fb5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2748)

  **Call shape [`crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2748):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  **C implementation:** [open.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fopen.c&lang=en#line-60)

  Source: [crypto_sign_ed25519.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-63) · [LMX adapter: crypto.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f0787149371a62cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3488)

  **Call shape [`crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3488):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  **C implementation:** [sign_ed25519.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-75)

  Source: [crypto_sign_ed25519.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-108) · [LMX adapter: crypto.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e28b01c0acb6ee09).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3458)

  **Call shape [`crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3458):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_verify(input_state input_sig input_pk)
  ```

  **C implementation:** [sign_ed25519.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-88)

  Source: [crypto_sign_ed25519.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-115) · [LMX adapter: crypto.lm2:3449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3449)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30034df8d6261474).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8527)

  **Call shape [`crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L8527):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_init(input_state)
  ```

  **C implementation:** [sign_ed25519.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-61)

  Source: [crypto_sign_ed25519.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-98) · [LMX adapter: crypto.lm2:8522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8522)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a7161a5250e1262).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8169)

  **Call shape [`crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8169):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_statebytes()
  ```

  **C implementation:** [sign_ed25519.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-9)

  Source: [crypto_sign_ed25519.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-20) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55c5e740b23b148d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3472)

  **Call shape [`crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L3472):**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_update(input_state input_m input_mlen)
  ```

  **C implementation:** [sign_ed25519.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fsign_ed25519.c&lang=en#line-68)

  Source: [crypto_sign_ed25519.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_ed25519.h&lang=en#line-102) · [LMX adapter: crypto.lm2:3463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dbde8dc087dfe443).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L5622)

  **Call shape [`crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L5622):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch(input_sm input_smlen_p input_m input_mlen input_sk)
  ```

  **C implementation:** [obsolete.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=en#line-32)

  Source: [crypto_sign_edwards25519sha512batch.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=en#line-31) · [LMX adapter: crypto.lm2:5591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bd9152bd04129abf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8643)

  LCOV_EXCL_START

  **Call shape [`crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8643):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(input_pk input_sk)
  ```

  **C implementation:** [obsolete.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=en#line-15)

  Source: [obsolete.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=en#line-13) · [crypto_sign_edwards25519sha512batch.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=en#line-47) · [LMX adapter: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_809d4cb687597562).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5552)

  **Call shape [`crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L5552):**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **C implementation:** [obsolete.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fed25519%2Fref10%2Fobsolete.c&lang=en#line-70)

  Source: [crypto_sign_edwards25519sha512batch.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign_edwards25519sha512batch.h&lang=en#line-39) · [LMX adapter: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_067601e59ab7bcf8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3532)

  **Call shape [`crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L3532):**

  ```lm2
  crypto\libsodium\crypto_sign_final_create(input_state input_sig input_siglen_p input_sk)
  ```

  **C implementation:** [crypto_sign.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-104)

  Source: [crypto_sign.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-93) · [LMX adapter: crypto.lm2:3521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3521)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c811036db2bdf5d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3502)

  **Call shape [`crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L3502):**

  ```lm2
  crypto\libsodium\crypto_sign_final_verify(input_state input_sig input_pk)
  ```

  **C implementation:** [crypto_sign.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-111)

  Source: [crypto_sign.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-99) · [LMX adapter: crypto.lm2:3493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_acab75be5cc25759).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8537)

  **Call shape [`crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L8537):**

  ```lm2
  crypto\libsodium\crypto_sign_init(input_state)
  ```

  **C implementation:** [crypto_sign.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-91)

  Source: [crypto_sign.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-85) · [LMX adapter: crypto.lm2:8532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8532)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d47244f4a9a9459c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8649)

  **Call shape [`crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8649):**

  ```lm2
  crypto\libsodium\crypto_sign_keypair(input_pk input_sk)
  ```

  **C implementation:** [crypto_sign.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-54)

  Source: [crypto_sign.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-58) · [LMX adapter: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec4aa024b096adb7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8174)

  **Call shape [`crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8174):**

  ```lm2
  crypto\libsodium\crypto_sign_messagebytes_max()
  ```

  **C implementation:** [crypto_sign.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-35)

  Source: [crypto_sign.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-46) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_353e847bfb09d589).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5561)

  **Call shape [`crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L5561):**

  ```lm2
  crypto\libsodium\crypto_sign_open(input_m input_mlen_p input_sm input_smlen input_pk)
  ```

  **C implementation:** [crypto_sign.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-68)

  Source: [crypto_sign.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-67) · [LMX adapter: crypto.lm2:5530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-5530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f2eec9bf3d88508).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6708)

  **Call shape [`crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6708):**

  ```lm2
  crypto\libsodium\crypto_sign_primitive()
  ```

  **C implementation:** [crypto_sign.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-41)

  Source: [crypto_sign.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-50) · [LMX adapter: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_75239c7e6dfd8d2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8179)

  **Call shape [`crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8179):**

  ```lm2
  crypto\libsodium\crypto_sign_publickeybytes()
  ```

  **C implementation:** [crypto_sign.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-23)

  Source: [crypto_sign.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-38) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9d638df1f19722b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8184)

  **Call shape [`crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8184):**

  ```lm2
  crypto\libsodium\crypto_sign_secretkeybytes()
  ```

  **C implementation:** [crypto_sign.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-29)

  Source: [crypto_sign.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93cae8478e61b619).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5000)

  **Call shape [`crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5000):**

  ```lm2
  crypto\libsodium\crypto_sign_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [crypto_sign.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-47)

  Source: [crypto_sign.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-53) · [LMX adapter: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e08f7d33e339091).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8189)

  **Call shape [`crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L8189):**

  ```lm2
  crypto\libsodium\crypto_sign_seedbytes()
  ```

  **C implementation:** [crypto_sign.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-17)

  Source: [crypto_sign.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-34) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e0dbffbcb135965).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8194)

  **Call shape [`crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8194):**

  ```lm2
  crypto\libsodium\crypto_sign_statebytes()
  ```

  **C implementation:** [crypto_sign.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-5)

  Source: [crypto_sign.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-26) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_534ff95bdb5404a6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3516)

  **Call shape [`crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L3516):**

  ```lm2
  crypto\libsodium\crypto_sign_update(input_state input_m input_mlen)
  ```

  **C implementation:** [crypto_sign.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-97)

  Source: [crypto_sign.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-88) · [LMX adapter: crypto.lm2:3507](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3507)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0baf56c99e9c5675).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2756)

  **Call shape [`crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2756):**

  ```lm2
  crypto\libsodium\crypto_sign_verify_detached(input_sig input_m input_mlen input_pk)
  ```

  **C implementation:** [crypto_sign.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_sign%2Fcrypto_sign.c&lang=en#line-84)

  Source: [crypto_sign.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_sign.h&lang=en#line-78) · [LMX adapter: crypto.lm2:2737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2737)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_070adc1cf1742d75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

### Signing and verification

Select a key and message or hash format; verification reports whether the signature is valid.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `priv_ctx`, `key`, `pk_type`, `type`, `otstype`, `rs_ctx` | A PK/RSA/LMS context selects the key and signature scheme; LMS type/otstype selects tree and one-time-signature parameters, and a restart context retains work. |
| `message`, `message_size`, `msg`, `msg_size`, `hash`, `hash_len`, `hashlen`, `md_alg` | Message forms take input bytes; hash forms take a completed digest and its algorithm. Lengths are bytes. |
| `sig`, `sig_size`, `sig_len`, `saltlen` | Sign writes a signature into a buffer of capacity sig_size; sig_len receives its length. RSA-PSS saltlen selects salt length. |
| `seed`, `seed_size`, `f_rng`, `p_rng` | LMS generation takes a seed and its length; operations requiring randomness take an RNG with its state. |
| `n`, `p`, `q`, `eddsa`, `x25519`, `X`, `Y`, `assign` | Ed25519 scalarmult reads n/p and writes q; conversion writes an EdDSA key from X25519. MPI conditional assign copies Y to X when assign selects it. |
| `hmac`, `key_size`, `data`, `datalen`, `pkcs7`, `cert` | The SHA-512/HMAC helper takes key and data; PKCS#7 verification takes a signed-data object, certificate and external message or hash. |
| `key_len` | `lms_export_public_key` output: bytes written to the public-key buffer. |

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4006)

  NOTE: Do not use the result of this function directly for key exchange.

  **Call shape [`crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L4006):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519(input_q input_n input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hash the result with the public keys in order to compute a shared
  secret key: H(q || client_pk || server_pk)

  Or unless this is not an option, use the crypto_kx() API instead.

  </details>

  **C implementation:** [scalarmult_ed25519_ref10.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-60)

  Source: [crypto_scalarmult_ed25519.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-21) · [LMX adapter: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3980) · [crypto_scalarmult_ed25519.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-30) · [LMX adapter: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a8be56e6988ce8d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3860)

  **Call shape [`crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3860):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base(input_q input_n)
  ```

  **C implementation:** [scalarmult_ed25519_ref10.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-98)

  Source: [crypto_scalarmult_ed25519.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-40) · [LMX adapter: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3841)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b524a891e1e09077).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3866)

  **Call shape [`crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3866):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(input_q input_n)
  ```

  **C implementation:** [scalarmult_ed25519_ref10.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-105)

  Source: [crypto_scalarmult_ed25519.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-44) · [LMX adapter: crypto.lm2:3841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3841)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8893937c329d29f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7975)

  **Call shape [`crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7975):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  ```

  <a id="worked-capi_775d9a54866f5668"></a>
  **LMX example · `crypto_scalarmult_ed25519_bytes`**

  How much space does a hexadecimal display of `crypto_scalarmult_ed25519_bytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [scalarmult_ed25519_ref10.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-112)

  Source: [crypto_scalarmult_ed25519.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-15) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_775d9a54866f5668).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4013)

  **Call shape [`crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L4013):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_noclamp(input_q input_n input_p)
  ```

  **C implementation:** [scalarmult_ed25519_ref10.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-67)

  Source: [crypto_scalarmult_ed25519.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-35) · [LMX adapter: crypto.lm2:3980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-3980)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_173817948c980ff9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980)

  **Call shape [`crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980):**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_scalarbytes()
  ```

  **C implementation:** [scalarmult_ed25519_ref10.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_scalarmult%2Fed25519%2Fref10%2Fscalarmult_ed25519_ref10.c&lang=en#line-118)

  Source: [crypto_scalarmult_ed25519.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_scalarmult_ed25519.h&lang=en#line-19) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1bb96ad1865c21c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L26656)

  **Call shape [`crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L26656):**

  ```lm2
  crypto\monocypher\crypto_sha512(input_hash input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-304)

  Source: [monocypher-ed25519.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-90) · [LMX adapter: crypto.lm2:26647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26647)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e861f9254ba496e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:90 (monocypher: crypto_sha512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-90) · [LMX adapter: crypto.lm2:26647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26647)

- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L26158)

  **Call shape [`crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L26158):**

  ```lm2
  crypto\monocypher\crypto_sha512_final(input_ctx input_hash)
  ```

  **C implementation:** [monocypher-ed25519.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-275)

  Source: [monocypher-ed25519.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-89) · [LMX adapter: crypto.lm2:26151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26151)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a027cc20a641bf6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:89 (monocypher: crypto_sha512_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-89) · [LMX adapter: crypto.lm2:26151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26151)

- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L26674)

  **Call shape [`crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L26674):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac(input_hmac input_key input_key_size input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-354)

  Source: [monocypher-ed25519.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-100) · [LMX adapter: crypto.lm2:26661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26661)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_cf86fd4fb260b8f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:100 (monocypher: crypto_sha512_hmac)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-100) · [LMX adapter: crypto.lm2:26661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26661)

- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L26195)

  **Call shape [`crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L26195):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_final(input_ctx input_hmac)
  ```

  **C implementation:** [monocypher-ed25519.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-338)

  Source: [monocypher-ed25519.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-99) · [LMX adapter: crypto.lm2:26189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26189)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_05e5221c2744eeae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:99 (monocypher: crypto_sha512_hmac_final)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-99) · [LMX adapter: crypto.lm2:26189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26189)

- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L26171)

  **Call shape [`crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L26171):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_init(input_ctx input_key input_key_size)
  ```

  **C implementation:** [monocypher-ed25519.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-315)

  Source: [monocypher-ed25519.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-95) · [LMX adapter: crypto.lm2:26163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26163)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_0feee801d7e96315).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:95 (monocypher: crypto_sha512_hmac_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-95) · [LMX adapter: crypto.lm2:26163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26163)

- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L26184)

  **Call shape [`crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L26184):**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_update(input_ctx input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-332)

  Source: [monocypher-ed25519.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-97) · [LMX adapter: crypto.lm2:26175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26175)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9d7fec1b59857b41).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: HMAC](https://en.wikipedia.org/wiki/HMAC) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:97 (monocypher: crypto_sha512_hmac_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-97) · [LMX adapter: crypto.lm2:26175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26175)

- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L26705)

  SHA 512 -------

  **Call shape [`crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L26705):**

  ```lm2
  crypto\monocypher\crypto_sha512_init(input_ctx)
  ```

  **C implementation:** [monocypher-ed25519.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-196)

  Source: [monocypher-ed25519.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-84) · [LMX adapter: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699) · [monocypher-ed25519.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-86) · [LMX adapter: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_485f062d722ec821).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:86 (monocypher: crypto_sha512_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-86) · [LMX adapter: crypto.lm2:26699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26699)

- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L26146)

  **Call shape [`crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L26146):**

  ```lm2
  crypto\monocypher\crypto_sha512_update(input_ctx input_message input_message_size)
  ```

  **C implementation:** [monocypher-ed25519.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=en#line-212)

  Source: [monocypher-ed25519.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-87) · [LMX adapter: crypto.lm2:26136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26136)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_6533ea3b35cd76ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: SHA-2](https://en.wikipedia.org/wiki/SHA-2) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher-ed25519.h:87 (monocypher: crypto_sha512_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=en#line-87) · [LMX adapter: crypto.lm2:26136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26136)

- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L26460)

  Conversion to EdDSA

  **Call shape [`crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L26460):**

  ```lm2
  crypto\monocypher\crypto_x25519_to_eddsa(input_eddsa input_x25519)
  ```

  **C implementation:** [monocypher.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=en#line-2389)

  Source: [monocypher.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-198) · [LMX adapter: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453) · [monocypher.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-199) · [LMX adapter: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_5ded4ce4c812af2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: EdDSA](https://en.wikipedia.org/wiki/EdDSA) · [Wikipedia: Cryptography](https://en.wikipedia.org/wiki/Cryptography) · [C source: monocypher.h:199 (monocypher: crypto_x25519_to_eddsa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=en#line-199) · [LMX adapter: crypto.lm2:26453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-26453)

- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17845)

  This function calculates an LMS public key from a LMS context that already contains a private key.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17845):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_calculate_public_key(input_ctx input_priv_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Before this function is called, the context must
  have been initialized and the context must contain
  a private key.

  </details>

  **C implementation:** [lms.c:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-654)

  Source: [lms.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-371) · [LMX adapter: crypto.lm2:17835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17835) · [lms.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-389) · [LMX adapter: crypto.lm2:17835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17835)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8b4c0116dbc9f6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13683)

  This function exports an LMS public key from a LMS public context that already contains a public key.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13683):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_export_public_key(input_ctx input_key input_key_size input_key_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Before this function is called, the context must
  have been initialized and the context must contain
  a public key.

  note: See IETF RFC8554 for details of the encoding of
  this public key.

  </details>

  **C implementation:** [lms.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-276)

  Source: [lms.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-273) · [LMX adapter: crypto.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13669) · [lms.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-296) · [LMX adapter: crypto.lm2:13669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e6cdaf59064ac3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L17786)

  This function generates an LMS private key, and stores in into an LMS private context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L17786):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_generate_private_key(input_ctx input_type input_otstype input_f_rng input_p_rng input_seed input_seed_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function is **not intended for use in
  production**, due to as-yet unsolved problems with
  handling stateful keys. The API for this function
  may change considerably in future versions.

  note: The seed must have at least 256 bits of entropy.

  </details>

  **C implementation:** [lms.c:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-571)

  Source: [lms.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-340) · [LMX adapter: crypto.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17767) · [lms.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-364) · [LMX adapter: crypto.lm2:17767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17767)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25c5ee8003093d28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17830)

  This function imports an LMS public key into a public LMS context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17830):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_import_public_key(input_ctx input_key input_key_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Before this function is called, the context must
  have been initialized.

  note: See IETF RFC8554 for details of the encoding of
  this public key.

  </details>

  **C implementation:** [lms.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-242)

  Source: [lms.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-251) · [LMX adapter: crypto.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17818) · [lms.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-270) · [LMX adapter: crypto.lm2:17818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17818)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dc953e8d87dd72f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L23645)

  This function uninitializes an LMS private context

  **Call shape [`mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L23645):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_free(input_ctx)
  ```

  **C implementation:** [lms.c:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-542)

  Source: [lms.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-332) · [LMX adapter: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23640) · [lms.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-338) · [LMX adapter: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77b463137e368745).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L23651)

  This function initializes an LMS private context

  **Call shape [`mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L23651):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_init(input_ctx)
  ```

  **C implementation:** [lms.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-537)

  Source: [lms.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-325) · [LMX adapter: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23640) · [lms.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-330) · [LMX adapter: crypto.lm2:23640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1a5997beae8ef7a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L23661)

  This function uninitializes an LMS public context

  **Call shape [`mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L23661):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_free(input_ctx)
  ```

  **C implementation:** [lms.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-233)

  Source: [lms.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-243) · [LMX adapter: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23656) · [lms.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-249) · [LMX adapter: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8ea7de770932be1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L23667)

  This function initializes an LMS public context

  **Call shape [`mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L23667):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_init(input_ctx)
  ```

  **C implementation:** [lms.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-228)

  Source: [lms.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-235) · [LMX adapter: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23656) · [lms.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-241) · [LMX adapter: crypto.lm2:23656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f36194e9291824a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17813)

  This function creates a LMS signature, using a LMS context that contains unused private keys.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17813):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_sign(input_ctx input_f_rng input_p_rng input_msg input_msg_size input_sig input_sig_size input_sig_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function is **not intended for use in
  production**, due to as-yet unsolved problems with
  handling stateful keys. The API for this function
  may change considerably in future versions.

  note: Before this function is called, the context must
  have been initialized and must contain a private
  key.

  note: Each of the LMOTS private keys inside a LMS private
  key can only be used once. If they are reused, then
  attackers may be able to forge signatures with that
  key. This is all handled transparently, but it is
  important to not perform copy operations on LMS
  contexts that contain private key material.

  </details>

  **C implementation:** [lms.c:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-704)

  Source: [lms.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-392) · [LMX adapter: crypto.lm2:17791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17791) · [lms.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-429) · [LMX adapter: crypto.lm2:17791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17791)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_edd338d36a379db5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13664)

  This function verifies a LMS signature, using a LMS context that contains a public key.

  **Result:** `0` on successful verification.
  A non-zero error code on failure.

  **Call shape [`mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13664):**

  ```lm2
  crypto\mbedtls\mbedtls_lms_verify(input_ctx input_msg input_msg_size input_sig input_sig_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Before this function is called, the context must
  have been initialized and must contain a public key
  (either by import or generation).

  </details>

  **C implementation:** [lms.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Flms.c&lang=en#line-304)

  Source: [lms.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-300) · [LMX adapter: crypto.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13648) · [lms.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Flms.h&lang=en#line-320) · [LMX adapter: crypto.lm2:13648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_20a46d5fbf27924b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L18338)

  Perform a safe conditional copy of MPI which doesn't reveal whether the condition was true or not.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L18338):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_assign(input_X input_Y input_assign)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is equivalent to
  `if( assign ) mbedtls_mpi_copy( X, Y );`
  except that it avoids leaking any information about whether
  the assignment was done or not (the above code may leak
  information through branch prediction and/or memory access
  patterns analysis).

  warning: If `assign` is neither 0 nor 1, the result of this function
  is indeterminate, and the resulting value in `X` might be
  neither its original value nor the value in `Y.`

  </details>

  Source: [bignum.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-316) · [LMX adapter: crypto.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18325) · [bignum.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-344) · [LMX adapter: crypto.lm2:18325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9591b3d5804a1a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18885)

  Make signature, including padding if relevant.

  **Result:** 0 on success, or a specific error code.

  **Call shape [`mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18885):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: For keys of type #MBEDTLS_PK_RSA, the signature algorithm is
  either PKCS#1 v1.5 or PSS (using the largest possible salt
  length up to the hash length), depending on the padding mode
  in the underlying RSA context. For a pk object constructed
  by parsing, this is PKCS#1 v1.5 by default. Use
  mbedtls_pk_sign_ext() to explicitly select a different
  algorithm.

  note: For RSA, md_alg may be MBEDTLS_MD_NONE if hash_len != 0.
  For ECDSA, md_alg may never be MBEDTLS_MD_NONE.

  </details>

  **C implementation:** [pk.c:1382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1382)

  Source: [pk.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-820) · [LMX adapter: crypto.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18860) · [pk.h:852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-852) · [LMX adapter: crypto.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18860)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ce172ca14aa133e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12134)

  Make signature given a signature type.

  **Result:** 0 on success, or a specific error code.

  **Call shape [`mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12134):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_ext(input_pk_type input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: When `pk_type` is #MBEDTLS_PK_RSASSA_PSS,
  see #PSA_ALG_RSA_PSS for a description of PSS options used.

  note: For RSA, md_alg may be MBEDTLS_MD_NONE if hash_len != 0.
  For ECDSA, md_alg may never be MBEDTLS_MD_NONE.

  </details>

  **C implementation:** [pk.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1395)

  Source: [pk.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-857) · [LMX adapter: crypto.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12107) · [pk.h:886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-886) · [LMX adapter: crypto.lm2:12107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0bf3a46353a49e4c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18855)

  Restartable version of `mbedtls_pk_sign`()

  **Result:** See `mbedtls_pk_sign`().
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Call shape [`mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18855):**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_restartable(input_ctx input_md_alg input_hash input_hash_len input_sig input_sig_size input_sig_len input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ecp_set_max_ops() to reduce blocking for ECC
  operations. For RSA, same as `mbedtls_pk_sign`().

  note: Performs the same job as `mbedtls_pk_sign`(), but can
  return early and restart according to the limit set with

  </details>

  **C implementation:** [pk.c:1328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpk.c&lang=en#line-1328)

  Source: [pk.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-894) · [LMX adapter: crypto.lm2:18827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18827) · [pk.h:923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpk.h&lang=en#line-923) · [LMX adapter: crypto.lm2:18827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18827)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8a45646325302d2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18955)

  Verification of PKCS #7 signature against a caller-supplied certificate.

  **Result:** 0 if the signature verifies, or a negative error code on failure.

  **Call shape [`mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18955):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_data_verify(input_pkcs7 input_cert input_data input_datalen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For each signer in the PKCS structure, this function computes
  a signature over the supplied data, using the supplied
  certificate and the same digest algorithm as specified by the
  signer. It then compares this signature against the
  signer's signature; verification succeeds if any comparison
  matches.

  This function does not use the certificates held within the
  PKCS #7 structure itself, and does not check that the
  certificate is signed by a trusted certification authority.

  note: This function internally calculates the hash on the supplied
  plain data for signature verification.

  note: For limitation on the supported hash algorithms, please refer
  to the note at the top of this document.

  </details>

  **C implementation:** [pkcs7.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-736)

  Source: [pkcs7.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-176) · [LMX adapter: crypto.lm2:18942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18942) · [pkcs7.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-204) · [LMX adapter: crypto.lm2:18942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18942)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b646b5b8b994f287).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18972)

  Verification of PKCS #7 signature against a caller-supplied certificate.

  **Result:** 0 if the signature verifies, or a negative error code on failure.

  **Call shape [`mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18972):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_hash_verify(input_pkcs7 input_cert input_hash input_hashlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For each signer in the PKCS structure, this function
  validates a signature over the supplied hash, using the
  supplied certificate and the same digest algorithm as
  specified by the signer. Verification succeeds if any
  signature is good.

  This function does not use the certificates held within the
  PKCS #7 structure itself, and does not check that the
  certificate is signed by a trusted certification authority.

  note: This function is different from mbedtls_pkcs7_signed_data_verify()
  in that it is directly passed the hash of the data.

  note: For limitation on the supported hash algorithms, please refer
  to the note at the top of this document.

  </details>

  **C implementation:** [pkcs7.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs7.c&lang=en#line-747)

  Source: [pkcs7.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-209) · [LMX adapter: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18959) · [pkcs7.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs7.h&lang=en#line-236) · [LMX adapter: crypto.lm2:18959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_165ef04735ac06a9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19404)

  This function performs a private RSA operation to sign a message digest using PKCS#1.

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19404):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is the generic wrapper for performing a PKCS#1
  signature.

  md_alg and `hash_id.`

  note: The `sig` buffer must be as large as the size
  of `ctx`->N. For example, 128 Bytes if RSA-1024 is used.

  note: For PKCS#1 v2.1 encoding, see comments on
  mbedtls_rsa_rsassa_pss_sign() for details on

  </details>

  **C implementation:** [rsa.c:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2551)

  Source: [rsa.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-823) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379) · [rsa.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-857) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b0e3359c402079f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19424)

  This function performs a PKCS#1 v1.5 signature operation (RSASSA-PKCS1-v1_5-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19424):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  **C implementation:** [rsa.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2482)

  Source: [rsa.h:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-865) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379) · [rsa.h:889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-889) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77c46faeda6c458b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19443)

  This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L19443):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The `hash_id` set in `ctx` by calling
  mbedtls_rsa_set_padding() selects the hash used for the
  encoding operation and for the mask generation function
  (MGF1). For more details on the encoding operation and the
  mask generation function, consult  RFC-3447: Public-Key
  Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography
  Specifications .

  note: This function always uses the maximum possible salt size,
  up to the length of the payload hash. This choice of salt
  size complies with FIPS 186-4 §5.5 (e) and RFC 8017 (PKCS#1
  v2.2) §9.1.1 step 3. Furthermore this function enforces a
  minimum salt size which is the hash size minus 2 bytes. If
  this minimum size is too large given the key size (the salt
  size, plus the hash size, plus 2 bytes must be no more than
  the key size in bytes), this function returns
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA.

  </details>

  **C implementation:** [rsa.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2329)

  Source: [rsa.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-950) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379) · [rsa.h:991](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-991) · [LMX adapter: crypto.lm2:19379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8760e18315731946).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19477)

  This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape [`mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L19477):**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign_ext(input_ctx input_f_rng input_p_rng input_md_alg input_hashlen input_hash input_saltlen input_sig)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The `hash_id` set in `ctx` by calling
  mbedtls_rsa_set_padding() selects the hash used for the
  encoding operation and for the mask generation function
  (MGF1). For more details on the encoding operation and the
  mask generation function, consult  RFC-3447: Public-Key
  Cryptography Standards (PKCS) #1 v2.1: RSA Cryptography
  Specifications .

  note: This function enforces that the provided salt length complies
  with FIPS 186-4 §5.5 (e) and RFC 8017 (PKCS#1 v2.2) §9.1.1
  step 3. The constraint is that the hash length plus the salt
  length plus 2 bytes must be at most the key length. If this
  constraint is not met, this function returns
  #MBEDTLS_ERR_RSA_BAD_INPUT_DATA.

  </details>

  **C implementation:** [rsa.c:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Frsa.c&lang=en#line-2313)

  Source: [rsa.h:898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-898) · [LMX adapter: crypto.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19448) · [rsa.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Frsa.h&lang=en#line-941) · [LMX adapter: crypto.lm2:19448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19448)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a23a8823579791a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: RSA cryptosystem](https://en.wikipedia.org/wiki/RSA_cryptosystem) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### ECDSA signatures

An ECDSA context connects curve parameters, a key and the message hash.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `grp`, `gid`, `bits`, `d`, `Q`, `rs_ctx` | The ECDSA context/group selects the curve; d is the private scalar for sign, and Q is the public point for verify. A restart context retains work between steps. |
| `hash`, `hlen`, `buf`, `blen`, `md_alg`, `f_rng`, `p_rng`, `f_rng_blind`, `p_rng_blind` | The signature is computed for a completed hash; md_alg selects hashing in the deterministic scheme. RNG and blinding RNG take their associated states. |
| `r`, `s`, `sig`, `slen`, `sig_size` | Low-level sign/verify uses an MPI r/s pair; read/write_signature uses an encoded signature with length/capacity. |
| `der`, `der_len`, `der_size`, `raw`, `raw_size`, `raw_len` | DER/raw conversion reads the source and writes the target, with separate input size, output capacity and actual length. |

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10741)

  This function checks whether a given group can be used for ECDSA.

  **Result:** `1` if the group can be used, `0` otherwise

  **Call shape [`mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L10741):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_can_do(input_gid)
  ```

  <a id="worked-capi_0b17f78b1f5992b4"></a>
  **LMX example · `mbedtls_ecdsa_can_do`**

  Compare the result of `mbedtls_ecdsa_can_do` with a reference value `expected` of the same type.

  ```lm2
  int: observed := crypto\mbedtls\mbedtls_ecdsa_can_do(gid)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [ecdsa.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-226)

  Source: [ecdsa.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-115) · [LMX adapter: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10727) · [ecdsa.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-123) · [LMX adapter: crypto.lm2:10727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0b17f78b1f5992b4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L21840)

  Convert an ECDSA signature from DER ASN.1 format to raw format.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL if `raw_size`
  is too small or if `bits` is larger than the
  largest supported curve.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if the data in
  An `MBEDTLS_ERR_ASN1_xxx` error code if

  **Call shape [`mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L21840):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_der_to_raw(input_bits input_der input_der_len input_raw input_raw_size input_raw_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  der is inconsistent with `bits.`
  der is malformed.

  </details>

  **C implementation:** [psa_util.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-556)

  Source: [psa_util.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-178) · [LMX adapter: crypto.lm2:21819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21819) · [psa_util.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-200) · [LMX adapter: crypto.lm2:21819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21819)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_db77b32522c81716).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L23475)

  This function frees an ECDSA context.

  **Upstream usage excerpt:**

  ```c

      exit_code = MBEDTLS_EXIT_SUCCESS;

  exit:

      mbedtls_ecdsa_free(&ctx_verify);
      mbedtls_ecdsa_free(&ctx_sign);
      mbedtls_ecp_point_free(&Q);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L23475):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [ecdsa.c:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-807)

  Source: [ecdsa.c:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-804) · [ecdsa.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-642) · [LMX adapter: crypto.lm2:23469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23469)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f853deb2e8076cf).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L16761)

  This function sets up an ECDSA context from an EC key pair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` code on failure.

  **Call shape [`mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L16761):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_from_keypair(input_ctx input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set context from an mbedtls_ecp_keypair

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-784)

  Source: [ecdsa.c:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-781) · [ecdsa.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-616) · [LMX adapter: crypto.lm2:16750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a1adb12e3ba678f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L16674)

  This function generates an ECDSA keypair on the given curve.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` code on failure.

  **Upstream usage excerpt:**

  ```c
  }

  mbedtls_printf(" ok\n  . Generating key pair...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_genkey(&ctx_sign, ECPARAMS,
                                  mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_genkey returned %d\n", ret);
      goto exit;
  }

  mbedtls_ecp_group_id grp_id = mbedtls_ecp_keypair_get_group_id(&ctx_sign);
  const mbedtls_ecp_curve_info *curve_info =
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L16674):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_genkey(input_ctx input_gid input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MBEDTLS_ECP_DP_XXX macros depending on configuration.
  NULL if `f_rng` doesn't need a context argument.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-767)

  Source: [ecdsa.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-597) · [LMX adapter: crypto.lm2:16661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16661) · [ecdsa.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-613) · [LMX adapter: crypto.lm2:16661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_141e1902bb439490).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L23481)

  This function initializes an ECDSA context.

  **Upstream usage excerpt:**

  ```c
  unsigned char sig[MBEDTLS_ECDSA_MAX_LEN];
  size_t sig_len;
  const char *pers = "ecdsa";
  ((void) argv);

  mbedtls_ecdsa_init(&ctx_sign);
  mbedtls_ecdsa_init(&ctx_verify);
  mbedtls_ctr_drbg_init(&ctr_drbg);

  memset(sig, 0, sizeof(sig));
  memset(message, 0x25, sizeof(message));

  if (argc != 1) {
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L23481):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ecdsa.c:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-799)

  Source: [ecdsa.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-796) · [ecdsa.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-634) · [LMX adapter: crypto.lm2:23469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23469)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0959a065d2bc5b94).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L21867)

  Convert an ECDSA signature from raw format to DER ASN.1 format.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL if `der_size`
  is too small or if `bits` is larger than the
  largest supported curve.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if one of the
  numbers in the signature is 0.

  **Call shape [`mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L21867):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_raw_to_der(input_bits input_raw input_raw_len input_der input_der_size input_der_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The behavior is undefined if `der` is null,
  even if `der_size` is 0.

  </details>

  **C implementation:** [psa_util.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-433)

  Source: [psa_util.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-146) · [LMX adapter: crypto.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21844) · [psa_util.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-175) · [LMX adapter: crypto.lm2:21844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21844)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a1fbed4e22ae1dd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16656)

  This function reads and verifies an ECDSA signature.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if signature is invalid.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH if there is a valid
  signature in `sig`, but its length is less than `siglen.`
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_ERR_MPI_XXX`
  error code on failure for any other reason.

  **Upstream usage excerpt:**

  ```c
   * Verify signature
   */
  mbedtls_printf(" ok\n  . Verifying signature...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_read_signature(&ctx_verify,
                                          hash, sizeof(hash),
                                          sig, sig_len)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_read_signature returned %d\n", ret);
      goto exit;
  }

  mbedtls_printf(" ok\n");
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16656):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature(input_ctx input_hash input_hlen input_sig input_slen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read and check signature

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated as
  defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.4, step 3.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-694)

  Source: [ecdsa.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-691) · [ecdsa.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-530) · [LMX adapter: crypto.lm2:16636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16636)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9c3c5b0aadc4e2ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16631)

  This function reads and verifies an ECDSA signature, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if signature is invalid.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH if there is a valid
  signature in `sig`, but its length is less than `siglen.`
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_ERR_MPI_XXX`
  error code on failure for any other reason.

  **Call shape [`mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16631):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature_restartable(input_ctx input_hash input_hlen input_sig input_slen input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Restartable read and check signature

  see: `mbedtls_ecdsa_read_signature`()

  note: This function is like `mbedtls_ecdsa_read_signature`()
  but it can return early and restart according to the limit
  set with `mbedtls_ecp_set_max_ops`() to reduce blocking.

  </details>

  **C implementation:** [ecdsa.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-705)

  Source: [ecdsa.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-702) · [ecdsa.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-561) · [LMX adapter: crypto.lm2:16607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_efa19559292f285b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23492)

  Free the components of a restart context.

  **Call shape [`mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L23492):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free the components of a restart context

  </details>

  **C implementation:** [ecdsa.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-834)

  Source: [ecdsa.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-831) · [ecdsa.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-660) · [LMX adapter: crypto.lm2:23486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d54335d9d5f6c8a7).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23498)

  Initialize a restart context.

  **Call shape [`mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L23498):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize a restart context

  </details>

  **C implementation:** [ecdsa.c:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-820)

  Source: [ecdsa.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-817) · [ecdsa.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-652) · [LMX adapter: crypto.lm2:23486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23486)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e75b8ceb002aafd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17277)

  This function computes the ECDSA signature of a previously-hashed message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX`
  or `MBEDTLS_MPI_XXX` error code on failure.

  **Call shape [`mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17277):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  blen is zero.
  NULL if `f_rng` doesn't need a context parameter.

  note: The deterministic version implemented in
  mbedtls_ecdsa_sign_det_ext() is usually preferred.

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated
  as defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.3, step 5.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-371)

  Source: [ecdsa.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-125) · [LMX adapter: crypto.lm2:17253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17253) · [ecdsa.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-162) · [LMX adapter: crypto.lm2:17253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70bab30f4955b1d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17248)

  This function computes the ECDSA signature of a previously-hashed message, deterministic version.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape [`mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L17248):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_ext(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For more information, see  RFC-6979: Deterministic
  Usage of the Digital Signature Algorithm (DSA) and Elliptic
  Curve Digital Signature Algorithm (ECDSA) .

  blen is zero.
  NULL.

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated as
  defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.3, step 5.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-461)

  Source: [ecdsa.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-167) · [LMX adapter: crypto.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17221) · [ecdsa.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-207) · [LMX adapter: crypto.lm2:17221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_df5e2bc4f6055e11).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17351)

  This function computes the ECDSA signature of a previously-hashed message, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see \c
  mbedtls_ecp_set_max_ops().
  Another `MBEDTLS_ERR_ECP_XXX`, \c
  MBEDTLS_ERR_MPI_XXX or `MBEDTLS_ERR_ASN1_XXX`
  error code on failure.

  **Call shape [`mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17351):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_restartable(input_grp input_r input_s input_d input_buf input_blen input_md_alg input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ecp_set_max_ops() to reduce blocking.

  blen is zero.
  NULL.
  NULL if `f_rng_blind` doesn't need a context parameter.

  note: This function is like \c
  mbedtls_ecdsa_sign_det_ext() but it can return
  early and restart according to the limit set with
  note: If the bitlength of the message hash is larger
  than the bitlength of the group order, then the
  hash is truncated as defined in  Standards for
  Efficient Cryptography Group (SECG): SEC1 Elliptic
  Curve Cryptography , section 4.1.3, step 5.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-388)

  Source: [ecdsa.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-286) · [LMX adapter: crypto.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17320) · [ecdsa.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-334) · [LMX adapter: crypto.lm2:17320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17320)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8410853f69de36e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17315)

  This function computes the ECDSA signature of a previously-hashed message, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see \c
  mbedtls_ecp_set_max_ops().
  Another `MBEDTLS_ERR_ECP_XXX`, \c
  MBEDTLS_ERR_MPI_XXX or `MBEDTLS_ERR_ASN1_XXX`
  error code on failure.

  **Call shape [`mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L17315):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_restartable(input_grp input_r input_s input_d input_buf input_blen input_f_rng input_p_rng input_f_rng_blind input_p_rng_blind input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  blen is zero.
  NULL if `f_rng` doesn't need a context parameter.
  NULL.
  NULL if `f_rng` doesn't need a context parameter.

  note: The deterministic version implemented in
  mbedtls_ecdsa_sign_det_restartable() is usually
  preferred.

  note: This function is like `mbedtls_ecdsa_sign`() but
  it can return early and restart according to the
  limit set with `mbedtls_ecp_set_max_ops`() to
  reduce blocking.

  note: If the bitlength of the message hash is larger
  than the bitlength of the group order, then the
  hash is truncated as defined in  Standards for
  Efficient Cryptography Group (SECG): SEC1 Elliptic
  Curve Cryptography , section 4.1.3, step 5.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-244)

  Source: [ecdsa.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-216) · [LMX adapter: crypto.lm2:17282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17282) · [ecdsa.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-271) · [LMX adapter: crypto.lm2:17282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-17282)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e093ad92f6da291c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16946)

  This function verifies the ECDSA signature of a previously-hashed message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape [`mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16946):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify(input_grp input_buf input_blen input_Q input_r input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  blen is zero.

  Verify ECDSA signature of hashed message

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated as
  defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.4, step 3.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-587)

  Source: [ecdsa.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-584) · [ecdsa.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-345) · [LMX adapter: crypto.lm2:16927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16927)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aafd7febd64749d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16974)

  This function verifies the ECDSA signature of a previously-hashed message, in a restartable manner

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape [`mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16974):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify_restartable(input_grp input_buf input_blen input_Q input_r input_s input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  blen is zero.

  Verify ECDSA signature of hashed message (SEC1 4.1.4)
  Obviously, compared to SEC1 4.1.3, we skip step 2 (hash message)

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated as
  defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.4, step 3.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-479)

  Source: [ecdsa.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-475) · [ecdsa.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-381) · [LMX adapter: crypto.lm2:16951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16951)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d9cc34047b48395).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16708)

  This function computes the ECDSA signature and writes it to a buffer, serialized as defined in RFC-4492: Elliptic Curve Cryptography (ECC) Cipher Suites for Transport Layer Security (TLS) .

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Upstream usage excerpt:**

  ```c
   * Sign message hash
   */
  mbedtls_printf("  . Signing message hash...");
  fflush(stdout);

  if ((ret = mbedtls_ecdsa_write_signature(&ctx_sign, MBEDTLS_MD_SHA256,
                                           hash, sizeof(hash),
                                           sig, sizeof(sig), &sig_len,
                                           mbedtls_ctr_drbg_random, &ctr_drbg)) != 0) {
      mbedtls_printf(" failed\n  ! mbedtls_ecdsa_write_signature returned %d\n", ret);
      goto exit;
  }
  mbedtls_printf(" ok (signature length = %u)\n", (unsigned int) sig_len);
  ```

  Example license — Apache-2.0.

  **Call shape [`mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16708):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` is `NULL` or doesn't use a context.

  MBEDTLS_ERR_ASN1_XXX error code on failure.

  warning: It is not thread-safe to use the same context in
  multiple threads.

  note: The deterministic version is used if
  #MBEDTLS_ECDSA_DETERMINISTIC is defined. For more
  information, see  RFC-6979: Deterministic Usage
  of the Digital Signature Algorithm (DSA) and Elliptic
  Curve Digital Signature Algorithm (ECDSA) .

  note: If the bitlength of the message hash is larger than the
  bitlength of the group order, then the hash is truncated as
  defined in  Standards for Efficient Cryptography Group
  (SECG): SEC1 Elliptic Curve Cryptography , section
  4.1.3, step 5.

  see: ecp.h

  </details>

  **C implementation:** [ecdsa.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-679)

  Source: [ecdsa.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-425) · [LMX adapter: crypto.lm2:16679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16679) · [ecdsa.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-474) · [LMX adapter: crypto.lm2:16679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16679)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fb7b3ec2a8d82e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16745)

  This function computes the ECDSA signature and writes it to a buffer, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Call shape [`mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16745):**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature_restartable(input_ctx input_md_alg input_hash input_hlen input_sig input_sig_size input_slen input_f_rng input_p_rng input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` is `NULL` or doesn't use a context.
  MBEDTLS_ERR_ASN1_XXX error code on failure.

  see: `mbedtls_ecdsa_write_signature`()

  note: This function is like `mbedtls_ecdsa_write_signature`()
  but it can return early and restart according to the limit
  set with `mbedtls_ecp_set_max_ops`() to reduce blocking.

  </details>

  **C implementation:** [ecdsa.c:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecdsa.c&lang=en#line-630)

  Source: [ecdsa.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-481) · [LMX adapter: crypto.lm2:16713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16713) · [ecdsa.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecdsa.h&lang=en#line-522) · [LMX adapter: crypto.lm2:16713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16713)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fce0a87b317b5a9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Elliptic Curve Digital Signature Algorithm](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Signing messages and precomputed hashes

Different forms accept a whole message or a precomputed hash; the algorithm is explicit.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `alg`, `operation` | Key is a PSA key ID, and alg selects the scheme. Operation stores interruptible sign/verify or incremental MAC state in the corresponding functions. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message takes message bytes; sign/verify_hash takes a completed digest. Lengths are bytes. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish writes a result with explicit capacity; verify reads a signature. Output length pointers receive the actual size. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20769)

  Finish the calculation of the MAC of a message.

  **Result:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `mac` buffer is too small. You can determine a
  sufficient buffer size by calling PSA_MAC_LENGTH().
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active mac sign
  operation), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg1_part1, sizeof(msg1_part1)));
  PSA_CHECK(psa_mac_update(&op, msg1_part2, sizeof(msg1_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  print_buf("msg1", out, out_len);

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  PSA_CHECK(psa_mac_sign_setup(&op, key, alg));
  PSA_CHECK(psa_mac_update(&op, msg2_part1, sizeof(msg2_part1)));
  PSA_CHECK(psa_mac_update(&op, msg2_part2, sizeof(msg2_part2)));
  PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20769):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_finish(input_operation input_mac input_mac_size input_mac_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application must call psa_mac_sign_setup() before calling this function.
  This function calculates the MAC of the message formed by concatenating
  the inputs passed to preceding calls to psa_mac_update().

  When this function returns successfully, the operation becomes inactive.
  If this function returns an error status, the operation enters an error
  state and must be aborted by calling psa_mac_abort().

  warning: Applications should not call this function if they expect
  a specific value for the MAC. Call psa_mac_verify_finish() instead.
  Beware that comparing integrity or authenticity data such as
  MAC values with a function such as `memcmp` is risky
  because the time taken by the comparison may leak information
  about the MAC value which could allow an attacker to guess
  a valid MAC and thereby bypass security controls.

  </details>

  **C implementation:** [psa_crypto.c:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2805)

  Source: [crypto.h:1469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1469) · [LMX adapter: crypto.lm2:20748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20748) · [crypto.h:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1514) · [LMX adapter: crypto.lm2:20748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_302d9355181427fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20725)

  Set up a multipart MAC calculation operation.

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

  **Upstream usage excerpt:**

  ```c
  /* prepare operation */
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
  ```

  Example license — Apache-2.0.

  **Call shape [`psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20725):**

  ```lm2
  crypto\mbedtls\psa_mac_sign_setup(input_operation input_key input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets up the calculation of the MAC
  (message authentication code) of a byte string.
  To verify the MAC of a message against an
  expected value, use psa_mac_verify_setup() instead.

  The sequence of operations to calculate a MAC is as follows:
  -# Allocate an operation object which will be passed to all the functions
  listed here.
  -# Initialize the operation object with one of the methods described in the
  documentation for #psa_mac_operation_t, e.g. #PSA_MAC_OPERATION_INIT.
  -# Call psa_mac_sign_setup() to specify the algorithm and key.
  -# Call psa_mac_update() zero, one or more times, passing a fragment
  of the message each time. The MAC that is calculated is the MAC
  of the concatenation of these messages in order.
  -# At the end of the message, call psa_mac_sign_finish() to finish
  calculating the MAC value and retrieve it.

  If an error occurs at any step after a call to psa_mac_sign_setup(), the
  operation will need to be reset by a call to psa_mac_abort(). The
  application may call psa_mac_abort() at any time after the operation
  has been initialized.

  After a successful call to psa_mac_sign_setup(), the application must
  eventually terminate the operation through one of the following methods:
  - A successful call to psa_mac_sign_finish().
  - A call to psa_mac_abort().

  key is not compatible with `alg.`
  alg is not supported or is not a MAC algorithm.

  </details>

  **C implementation:** [psa_crypto.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2757)

  Source: [crypto.h:1315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1315) · [LMX adapter: crypto.lm2:20705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20705) · [crypto.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-1373) · [LMX adapter: crypto.lm2:20705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20705)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ae960f8bc813cac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12466)

  Sign a hash or short message with a private key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `signature` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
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

  **Call shape [`psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12466):**

  ```lm2
  crypto\mbedtls\psa_sign_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that to perform a hash-and-sign signature algorithm, you must
  first calculate the hash by calling psa_hash_setup(), psa_hash_update()
  and psa_hash_finish(), or alternatively by calling psa_hash_compute().
  Then pass the resulting hash as the `hash`
  parameter to this function. You can use #PSA_ALG_SIGN_GET_HASH(`alg`)
  to determine the hash algorithm to use.

  </details>

  **C implementation:** [psa_crypto.c:3358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3358)

  Source: [crypto.h:2971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2971) · [LMX adapter: crypto.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12436) · [crypto.h:3017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3017) · [LMX adapter: crypto.lm2:12436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8bb76f84ec6d30e9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24155)

  Abort a sign hash operation.

  **Result:** #PSA_SUCCESS
  The operation was aborted successfully.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24155):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_sign_hash_get_num_ops() if required
  before calling.

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: This function is the only function that clears
  the number of ops completed as part of the
  operation. Please ensure you copy this value via
  note: Aborting an operation frees all associated
  resources except for the `operation` structure
  itself. Once aborted, the operation object can
  be reused for another operation by calling \c
  psa_sign_hash_start() again.

  note: You may call this function any time after the
  operation object has been initialized. In
  particular, calling `psa_sign_hash_abort`()
  after the operation has already been terminated
  by a call to `psa_sign_hash_abort`() or
  psa_sign_hash_complete() is safe.

  </details>

  **C implementation:** [psa_crypto.c:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3755)

  Source: [crypto.h:4753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4753) · [LMX adapter: crypto.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24146) · [crypto.h:4790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4790) · [LMX adapter: crypto.lm2:24146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69c49da692b31613).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21072)

  Continue and eventually complete the action of signing a hash or short message with a private key, in an interruptible manner.

  **Result:** #PSA_SUCCESS
  Operation completed successfully

  #PSA_OPERATION_INCOMPLETE
  Operation was interrupted due to the setting of \c
  psa_interruptible_set_max_ops(). There is still work to be done.
  Call this function again with the same operation object.

  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `signature` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`

  #PSA_ERROR_BAD_STATE
  An operation was not previously started on this context via
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has either not been previously initialized by
  psa_crypto_init() or you did not previously call
  psa_sign_hash_start() with this operation object. It is
  implementation-dependent whether a failure to initialize results in
  this error code.

  **Call shape [`psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21072):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_complete(input_operation input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_sign_hash() but this function can return
  early and resume according to the limit set with
  psa_interruptible_set_max_ops() to reduce the
  maximum time spent in a function call.

  psa_sign_hash_abort() at any point if they no
  longer want the result.

  psa_sign_hash_abort().

  psa_sign_hash_start().

  see: `psa_sign_hash_start`()

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: This function combined with \c
  psa_sign_hash_start() is equivalent to
  note: Users should call this function on the same
  operation object repeatedly until it either
  returns 0 or an error. This function will return
  #PSA_OPERATION_INCOMPLETE if there is more work
  to do. Alternatively users can call
  note: When this function returns successfully, the
  operation becomes inactive. If this function
  returns an error status, the operation enters an
  error state and must be aborted by calling

  </details>

  **C implementation:** [psa_crypto.c:3701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3701)

  Source: [crypto.h:4660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4660) · [LMX adapter: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21042) · [crypto.h:4748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4748) · [LMX adapter: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7b6fdd6c2f64a8c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23160)

  Get the number of ops that a hash signing operation has taken so far. If the operation has completed, then this will represent the number of ops required for the entire operation. After initialization or calling psa_sign_hash_interruptible_abort() on the operation, a value of 0 will be returned.

  **Result:** Number of ops that the operation has taken so
  far.

  **Call shape [`psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23160):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_get_num_ops(input_operation)
  ```

  <a id="worked-capi_c39097a504378de3"></a>
  **LMX example · `psa_sign_hash_get_num_ops`**

  Compare the result of `psa_sign_hash_get_num_ops` with a threshold of 16, including the boundary.

  ```lm2
  uint32_t: measured := crypto\mbedtls\psa_sign_hash_get_num_ops(operation)
  int: atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  note: This interface is guaranteed re-entrant and
  thus may be called from driver code.

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  This is a helper provided to help you tune the
  value passed to \c
  psa_interruptible_set_max_ops().

  </details>

  **C implementation:** [psa_crypto.c:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3595)

  Source: [crypto.h:4528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4528) · [LMX adapter: crypto.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23150) · [crypto.h:4554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4554) · [LMX adapter: crypto.lm2:23150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c39097a504378de3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22071)

  **Call shape [`psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22071):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_interruptible_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-477) · [LMX adapter: crypto.lm2:22066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22066)

  Source: [crypto_struct.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-477) · [LMX adapter: crypto.lm2:22066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22066)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a560acf0821d733).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21037)

  Start signing a hash or short message with a private key, in an interruptible manner.

  **Result:** #PSA_SUCCESS
  The operation started successfully - call `psa_sign_hash_complete`()
  with the same context to complete the operation

  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_SIGN_HASH flag, or it does
  not permit the requested algorithm.
  #PSA_ERROR_BAD_STATE
  An operation has previously been started on this context, and is
  still in progress.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21037):**

  ```lm2
  crypto\mbedtls\psa_sign_hash_start(input_operation input_key input_alg input_hash input_hash_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_sign_hash() but
  psa_sign_hash_complete() can return early and
  resume according to the limit set with \c
  psa_interruptible_set_max_ops() to reduce the
  maximum time spent in a function call.

  psa_sign_hash_abort() at any point if they no
  longer want the result.

  see: `psa_sign_hash_complete`()

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: This function combined with \c
  psa_sign_hash_complete() is equivalent to
  note: Users should call `psa_sign_hash_complete`()
  repeatedly on the same context after a
  successful call to this function until \c
  psa_sign_hash_complete() either returns 0 or an
  error. `psa_sign_hash_complete`() will return
  #PSA_OPERATION_INCOMPLETE if there is more work
  to do. Alternatively users can call
  note: If this function returns an error status, the
  operation enters an error state and must be
  aborted by calling `psa_sign_hash_abort`().

  </details>

  **C implementation:** [psa_crypto.c:3630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3630)

  Source: [crypto.h:4584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4584) · [LMX adapter: crypto.lm2:21009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21009) · [crypto.h:4655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4655) · [LMX adapter: crypto.lm2:21009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21009)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_867ffa6e3de19643).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L12590)

  Sign a message with a private key. For hash-and-sign algorithms, this includes the hashing step.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_SIGN_MESSAGE flag,
  or it does not permit the requested algorithm.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `signature` buffer is too small. You can
  determine a sufficient buffer size by calling
  #PSA_SIGN_OUTPUT_SIZE(`key_type`, `key_bits`, `alg`)
  where `key_type` and `key_bits` are the type and bit-size
  respectively of `key.`
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L12590):**

  ```lm2
  crypto\mbedtls\psa_sign_message(input_key input_alg input_input input_input_length input_signature input_signature_size input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  key.

  note: To perform a multi-part hash-and-sign signature algorithm, first use
  a multi-part hash operation and then pass the resulting hash to
  psa_sign_hash(). PSA_ALG_GET_HASH(`alg`) can be used to determine the
  hash algorithm to use.

  </details>

  **C implementation:** [psa_crypto.c:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3226)

  Source: [crypto.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2854) · [LMX adapter: crypto.lm2:12555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12555) · [crypto.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2912) · [LMX adapter: crypto.lm2:12555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8e8c0e9c81efc16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L12431)

  Verify the signature of a message with a public key, using a hash-and-sign verification algorithm.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_SIGN_MESSAGE flag,
  or it does not permit the requested algorithm.
  #PSA_ERROR_INVALID_SIGNATURE
  The calculation was performed successfully, but the passed signature
  is not a valid signature.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L12431):**

  ```lm2
  crypto\mbedtls\psa_verify_message(input_key input_alg input_input input_input_length input_signature input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  key.

  note: To perform a multi-part hash-and-sign signature verification
  algorithm, first use a multi-part hash operation to hash the message
  and then pass the resulting hash to psa_verify_hash().
  PSA_ALG_GET_HASH(`alg`) can be used to determine the hash algorithm
  to use.

  </details>

  **C implementation:** [psa_crypto.c:3285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3285)

  Source: [crypto.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2920) · [LMX adapter: crypto.lm2:12404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12404) · [crypto.h:2964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-2964) · [LMX adapter: crypto.lm2:12404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12404)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a28758fc64492e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12370)

  Verify the signature of a hash or short message using a public key.

  **Result:** #PSA_SUCCESS
  The signature is valid.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The calculation was performed successfully, but the passed
  signature is not a valid signature.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L12370):**

  ```lm2
  crypto\mbedtls\psa_verify_hash(input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that to perform a hash-and-sign signature algorithm, you must
  first calculate the hash by calling psa_hash_setup(), psa_hash_update()
  and psa_hash_finish(), or alternatively by calling psa_hash_compute().
  Then pass the resulting hash as the `hash`
  parameter to this function. You can use #PSA_ALG_SIGN_GET_HASH(`alg`)
  to determine the hash algorithm to use.

  </details>

  **C implementation:** [psa_crypto.c:3431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3431)

  Source: [crypto.h:3025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3025) · [LMX adapter: crypto.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12344) · [crypto.h:3068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-3068) · [LMX adapter: crypto.lm2:12344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7817cb9c14792d5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24169)

  Abort a verify hash operation.

  **Result:** #PSA_SUCCESS
  The operation was aborted successfully.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24169):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_abort(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_verify_hash_get_num_ops() if required
  before calling.

  warning: This is a beta API, and thus subject to change at
  any point. It is not bound by the usual interface
  stability promises.

  note: This function is the only function that clears the
  number of ops completed as part of the operation.
  Please ensure you copy this value via
  note: Aborting an operation frees all associated
  resources except for the operation structure
  itself. Once aborted, the operation object can be
  reused for another operation by calling \c
  psa_verify_hash_start() again.

  note: You may call this function any time after the
  operation object has been initialized.
  In particular, calling `psa_verify_hash_abort`()
  after the operation has already been terminated by
  a call to `psa_verify_hash_abort`() or
  psa_verify_hash_complete() is safe.

  </details>

  **C implementation:** [psa_crypto.c:3899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3899)

  Source: [crypto.h:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4947) · [LMX adapter: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24160) · [crypto.h:4984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4984) · [LMX adapter: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_76191315bae09984).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24190)

  Continue and eventually complete the action of reading and verifying a hash or short message signed with a private key, in an interruptible manner.

  **Result:** #PSA_SUCCESS
  Operation completed successfully, and the passed signature is valid.

  #PSA_OPERATION_INCOMPLETE
  Operation was interrupted due to the setting of \c
  psa_interruptible_set_max_ops(). There is still work to be done.
  Call this function again with the same operation object.

  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The calculation was performed successfully, but the passed
  signature is not a valid signature.
  #PSA_ERROR_BAD_STATE
  An operation was not previously started on this context via
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has either not been previously initialized by
  psa_crypto_init() or you did not previously call
  psa_verify_hash_start() on this object. It is
  implementation-dependent whether a failure to initialize results in
  this error code.

  **Call shape [`psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L24190):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_complete(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_verify_hash() but this function can
  return early and resume according to the limit
  set with `psa_interruptible_set_max_ops`() to
  reduce the maximum time spent in a function
  call.

  psa_verify_hash_abort() at any point if they
  no longer want the result.

  psa_verify_hash_abort().

  psa_verify_hash_start().

  see: `psa_verify_hash_start`()

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: This function combined with \c
  psa_verify_hash_start() is equivalent to
  note: Users should call this function on the same
  operation object repeatedly until it either
  returns 0 or an error. This function will return
  #PSA_OPERATION_INCOMPLETE if there is more work
  to do. Alternatively users can call
  note: When this function returns successfully, the
  operation becomes inactive. If this function
  returns an error status, the operation enters an
  error state and must be aborted by calling

  </details>

  **C implementation:** [psa_crypto.c:3868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3868)

  Source: [crypto.h:4873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4873) · [LMX adapter: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24160) · [crypto.h:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4944) · [LMX adapter: crypto.lm2:24160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24160)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a907a2382f559583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23175)

  Get the number of ops that a hash verification operation has taken so far. If the operation has completed, then this will represent the number of ops required for the entire operation. After initialization or calling \c psa_verify_hash_interruptible_abort() on the operation, a value of 0 will be returned.

  **Result:** Number of ops that the operation has taken so
  far.

  **Call shape [`psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L23175):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_get_num_ops(input_operation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  This is a helper provided to help you tune the
  value passed to \c
  psa_interruptible_set_max_ops().

  </details>

  **C implementation:** [psa_crypto.c:3601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3601)

  Source: [crypto.h:4557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4557) · [LMX adapter: crypto.lm2:23165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23165) · [crypto.h:4581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4581) · [LMX adapter: crypto.lm2:23165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e821459eab8605d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22079)

  **Call shape [`psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22079):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_interruptible_operation_init()
  ```

  **Implementation in header:** [crypto_struct.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-515) · [LMX adapter: crypto.lm2:22074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22074)

  Source: [crypto_struct.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-515) · [LMX adapter: crypto.lm2:22074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22074)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9ae587a4f4d3b72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21108)

  Start reading and verifying a hash or short message, in an interruptible manner.

  **Result:** #PSA_SUCCESS
  The operation started successfully - please call \c
  psa_verify_hash_complete() with the same context to complete the
  operation.

  #PSA_ERROR_BAD_STATE
  Another operation has already been started on this context, and is
  still in progress.

  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_VERIFY_HASH flag, or it does
  not permit the requested algorithm.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  PSA_ERROR_DATA_CORRUPT \emptydescription
  PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L21108):**

  ```lm2
  crypto\mbedtls\psa_verify_hash_start(input_operation input_key input_alg input_hash input_hash_length input_signature input_signature_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  psa_verify_hash() but \c
  psa_verify_hash_complete() can return early and
  resume according to the limit set with \c
  psa_interruptible_set_max_ops() to reduce the
  maximum time spent in a function.

  psa_verify_hash_abort() at any point if they
  no longer want the result.

  see: `psa_verify_hash_complete`()

  warning: This is a beta API, and thus subject to change
  at any point. It is not bound by the usual
  interface stability promises.

  note: This function combined with \c
  psa_verify_hash_complete() is equivalent to
  note: Users should call `psa_verify_hash_complete`()
  repeatedly on the same operation object after a
  successful call to this function until \c
  psa_verify_hash_complete() either returns 0 or
  an error. `psa_verify_hash_complete`() will
  return #PSA_OPERATION_INCOMPLETE if there is
  more work to do. Alternatively users can call
  note: If this function returns an error status, the
  operation enters an error state and must be
  aborted by calling `psa_verify_hash_abort`().

  </details>

  **C implementation:** [psa_crypto.c:3795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-3795)

  Source: [crypto.h:4793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4793) · [LMX adapter: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21077) · [crypto.h:4867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4867) · [LMX adapter: crypto.lm2:21077](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21077)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7137050c5fcab21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographic hash function](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
