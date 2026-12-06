# Digital signatures

Digital signatures — the libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

A private key creates a signature and a public key verifies it. Detached variants pass the signature separately from the message. Point and scalar operations are separate families used as building blocks of cryptographic algorithms.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Monocypher | [Help](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Encryption, hashing, key exchange and digital signatures. |

<a id="purpose-signatures"></a>
## Digital signatures

### Ed25519 points and scalars

These operations perform group arithmetic and validate element representations.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `q`, `r`, `h` | Add/sub reads encoded points p/q and writes r; from_hash/from_uniform maps h to a point. Bytes/hashbytes/uniformbytes return the sizes. |
| `x`, `y`, `z`, `s`, `comp`, `recip`, `neg` | Scalar operations use 32-byte scalars. Reduce reads 64 bytes and writes 32; random creates a scalar, while complement/invert/negate writes a separate result. |

- [`crypto\crypto_core_ed25519_add`](../../docs/core_catalog/bindings/crypto.lm2#L3261)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_add(r := input_r; p := input_p; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1edd54cdf12b2223).

- [`crypto\crypto_core_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6585)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_ed25519.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L13)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4e7670a67d0de050).

- [`crypto\crypto_core_ed25519_from_hash`](../../docs/core_catalog/bindings/crypto.lm2#L3516)

  LCOV_EXCL_START

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_hash(p := input_p; h := input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [core_ed25519.c:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L73) · [crypto_core_ed25519.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6e339f142f3fe12b).

- [`crypto\crypto_core_ed25519_from_uniform`](../../docs/core_catalog/bindings/crypto.lm2#L3540)

  Removal notice: this function is undocumented and has been marked as deprecated since 2019. It will be removed. Bindings should not refer to it.

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_from_uniform(p := input_p; r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L45) · [crypto_core_ed25519.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9566338db6c46a1d).

- [`crypto\crypto_core_ed25519_hashbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6590)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_hashbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32908c08ebb373fc).

- [`crypto\crypto_core_ed25519_is_valid_point`](../../docs/core_catalog/bindings/crypto.lm2#L1771)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_is_valid_point(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_28b967732bb4b42f).

- [`crypto\crypto_core_ed25519_nonreducedscalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6595)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_nonreducedscalarbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_ed25519.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b9cb3e7a9eaa5191).

- [`crypto\crypto_core_ed25519_random`](../../docs/core_catalog/bindings/crypto.lm2#L1809)

  LCOV_EXCL_STOP

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_random(p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [core_ed25519.c:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_core/ed25519/core_ed25519.c#L81) · [crypto_core_ed25519.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8985f5e5fc4263ad).

- [`crypto\crypto_core_ed25519_scalar_add`](../../docs/core_catalog/bindings/crypto.lm2#L3307)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_add(z := input_z; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa38461222462ad6).

- [`crypto\crypto_core_ed25519_scalar_complement`](../../docs/core_catalog/bindings/crypto.lm2#L3460)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_complement(comp := input_comp; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4ce162dd678d5ff).

- [`crypto\crypto_core_ed25519_scalar_invert`](../../docs/core_catalog/bindings/crypto.lm2#L3592)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_invert(recip := input_recip; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_76421f214fef5522).

- [`crypto\crypto_core_ed25519_scalar_mul`](../../docs/core_catalog/bindings/crypto.lm2#L3314)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_mul(z := input_z; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6cf363b04ce9f88d).

- [`crypto\crypto_core_ed25519_scalar_negate`](../../docs/core_catalog/bindings/crypto.lm2#L3498)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_negate(neg := input_neg; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_efd1119ea003e1cf).

- [`crypto\crypto_core_ed25519_scalar_random`](../../docs/core_catalog/bindings/crypto.lm2#L1870)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_random(r := input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_defca0679ddc5cc2).

- [`crypto\crypto_core_ed25519_scalar_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L3609)

  The interval `s` is sampled from should be at least 317 bits to ensure almost uniformity of `r` over `L`.

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_reduce(r := input_r; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L92) · [crypto_core_ed25519.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_00db3485b0d7759e).

- [`crypto\crypto_core_ed25519_scalar_sub`](../../docs/core_catalog/bindings/crypto.lm2#L3321)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalar_sub(z := input_z; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a67842aa64e5e04b).

- [`crypto\crypto_core_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6600)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_scalarbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_ed25519.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_68eab4eb1d113d81).

- [`crypto\crypto_core_ed25519_sub`](../../docs/core_catalog/bindings/crypto.lm2#L3268)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_sub(r := input_r; p := input_p; q := input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_core_ed25519.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_067129486c90a05a).

- [`crypto\crypto_core_ed25519_uniformbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6605)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_core_ed25519_uniformbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_core_ed25519.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_core_ed25519.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_373b222e083552bf).

### Ed25519 and EdDSA signatures

Key preparation, signing and verification use a matching variant and message format.

| Arguments | Purpose and use |
| --- | --- |
| `secret_key`, `sk`, `public_key`, `pk`, `seed` | Keypair writes secret key[64] and public key[32] from seed[32]. Sign takes the secret key, while check/verify takes the public key. |
| `message`, `message_size`, `m`, `mlen`, `message_hash`, `state` | The ordinary form reads message bytes; Monocypher ph form takes a 64-byte prehash. Incremental libsodium ph form stores hashing in state. |
| `signature`, `sig`, `siglen_p`, `sm`, `smlen_p`, `smlen`, `mlen_p` | A detached signature is 64 bytes; signed-message form combines signature and message. Sign writes the result, while open recovers m and its length. |
| `h_ram`, `r`, `a`, `b`, `c`, `reduced`, `expanded`, `point`, `scalar`, `in`, `out` | Low-level EdDSA operations work with points and scalars. Reduce maps expanded[64] to reduced[32]; mul_add computes r = a × b + c for 32-byte scalars. |
| `x25519`, `eddsa`, `curve25519_pk`, `ed25519_pk`, `curve25519_sk`, `ed25519_sk` | Conversion takes a source-scheme key and writes the target representation; public/private forms use different functions. |

- [`crypto\crypto_ed25519_check`](../../docs/core_catalog/bindings/crypto.lm2#L23457)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_ed25519_check(signature := input_signature; public_key := input_public_key; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:124](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_6149a30314b9161b).

- [`crypto\crypto_ed25519_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L23737)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_ed25519_key_pair(secret_key := input_secret_key; public_key := input_public_key; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:118](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L118)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4b0dd7136ba9083e).

- [`crypto\crypto_ed25519_ph_check`](../../docs/core_catalog/bindings/crypto.lm2#L23479)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_check(signature := input_signature; public_key := input_public_key; message_hash := input_message_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:132](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L132)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a78da4aa22380e2d).

- [`crypto\crypto_ed25519_ph_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23701)

  Pre-hash variants

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_ed25519_ph_sign(signature := input_signature; secret_key := input_secret_key; message_hash := input_message_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:128](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L128) · [monocypher-ed25519.h:129](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L129)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a587bd3d7d067776).

- [`crypto\crypto_ed25519_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23716)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_ed25519_sign(signature := input_signature; secret_key := input_secret_key; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:121](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_01844052d53afd94).

- [`crypto\crypto_eddsa_check`](../../docs/core_catalog/bindings/crypto.lm2#L23465)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_check(signature := input_signature; public_key := input_public_key; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:225](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b2fea0e053aea5d6).

- [`crypto\crypto_eddsa_check_equation`](../../docs/core_catalog/bindings/crypto.lm2#L23493)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_check_equation(signature := input_signature; public_key := input_public_key; h_ram := input_h_ram)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:240](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L240)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_dae24583143a317a).

- [`crypto\crypto_eddsa_key_pair`](../../docs/core_catalog/bindings/crypto.lm2#L23744)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_key_pair(secret_key := input_secret_key; public_key := input_public_key; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:219](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L219)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_8b14b575f514e503).

- [`crypto\crypto_eddsa_mul_add`](../../docs/core_catalog/bindings/crypto.lm2#L23658)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_mul_add(r := input_r; a := input_a; b := input_b; c := input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:235](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L235)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_00f4586875e3d90b).

- [`crypto\crypto_eddsa_reduce`](../../docs/core_catalog/bindings/crypto.lm2#L23616)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_reduce(reduced := input_reduced; expanded := input_expanded)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:234](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L234)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_4be0922f97fad5d2).

- [`crypto\crypto_eddsa_scalarbase`](../../docs/core_catalog/bindings/crypto.lm2#L23583)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_scalarbase(point := input_point; scalar := input_scalar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:239](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L239)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b08c4fc83c8e243d).

- [`crypto\crypto_eddsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L23724)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_sign(signature := input_signature; secret_key := input_secret_key; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:222](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L222)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b38ee4947a17e7c4).

- [`crypto\crypto_eddsa_to_x25519`](../../docs/core_catalog/bindings/crypto.lm2#L23605)

  Conversion to X25519

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_to_x25519(x25519 := input_x25519; eddsa := input_eddsa)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:229](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L229) · [monocypher.h:230](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L230)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1a96c4d4019746d8).

- [`crypto\crypto_eddsa_trim_scalar`](../../docs/core_catalog/bindings/crypto.lm2#L23556)

  EdDSA building blocks

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_eddsa_trim_scalar(out := input_out; in := input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:232](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L232) · [monocypher.h:233](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_afb124e58d90502c).

- [`crypto\crypto_sign`](../../docs/core_catalog/bindings/crypto.lm2#L3970)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf6466e23bdff68b).

- [`crypto\crypto_sign_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7614)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a501c1cdc87c9eb).

- [`crypto\crypto_sign_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3944)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_detached(sig := input_sig; siglen_p := input_siglen_p; m := input_m; mlen := input_mlen; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_62635e0dd688d303).

- [`crypto\crypto_sign_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L3979)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_afb45f8c4158ed9d).

- [`crypto\crypto_sign_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7619)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L24)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_794507d2d698b7fa).

- [`crypto\crypto_sign_ed25519_detached`](../../docs/core_catalog/bindings/crypto.lm2#L3953)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_detached(sig := input_sig; siglen_p := input_siglen_p; m := input_m; mlen := input_mlen; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4242ee3164ed2ec).

- [`crypto\crypto_sign_ed25519_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L1849)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_453ab15a2dc30db0).

- [`crypto\crypto_sign_ed25519_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7624)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b60dd59bd05c47fc).

- [`crypto\crypto_sign_ed25519_open`](../../docs/core_catalog/bindings/crypto.lm2#L3909)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L49)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_98819c66a57a5d7d).

- [`crypto\crypto_sign_ed25519_pk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3477)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_pk_to_curve25519(curve25519_pk := input_curve25519_pk; ed25519_pk := input_ed25519_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L79)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67897461798d4aa7).

- [`crypto\crypto_sign_ed25519_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7629)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f65d935006711180).

- [`crypto\crypto_sign_ed25519_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7634)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ff03864e6c86360f).

- [`crypto\crypto_sign_ed25519_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4443)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8a66c83e5362cc0e).

- [`crypto\crypto_sign_ed25519_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7639)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d2a5d48b54ba8861).

- [`crypto\crypto_sign_ed25519_sk_to_curve25519`](../../docs/core_catalog/bindings/crypto.lm2#L3488)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_curve25519(curve25519_sk := input_curve25519_sk; ed25519_sk := input_ed25519_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56d8d936ef8e13f7).

- [`crypto\crypto_sign_ed25519_sk_to_pk`](../../docs/core_catalog/bindings/crypto.lm2#L3527)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_pk(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d0425c29ebd86f96).

- [`crypto\crypto_sign_ed25519_sk_to_seed`](../../docs/core_catalog/bindings/crypto.lm2#L3627)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_sk_to_seed(seed := input_seed; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_18ded24660b15fb5).

- [`crypto\crypto_sign_ed25519_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2506)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519_verify_detached(sig := input_sig; m := input_m; mlen := input_mlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f0787149371a62cf).

- [`crypto\crypto_sign_ed25519ph_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L5733)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_create(state := input_state; sig := input_sig; siglen_p := input_siglen_p; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e28b01c0acb6ee09).

- [`crypto\crypto_sign_ed25519ph_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L5717)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_final_verify(state := input_state; sig := input_sig; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_30034df8d6261474).

- [`crypto\crypto_sign_ed25519ph_init`](../../docs/core_catalog/bindings/crypto.lm2#L7959)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_init(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a7161a5250e1262).

- [`crypto\crypto_sign_ed25519ph_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7644)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign_ed25519.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L20)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55c5e740b23b148d).

- [`crypto\crypto_sign_ed25519ph_update`](../../docs/core_catalog/bindings/crypto.lm2#L5703)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_ed25519ph_update(state := input_state; m := input_m; mlen := input_mlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_ed25519.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_ed25519.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dbde8dc087dfe443).

- [`crypto\crypto_sign_edwards25519sha512batch`](../../docs/core_catalog/bindings/crypto.lm2#L3988)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch(sm := input_sm; smlen_p := input_smlen_p; m := input_m; mlen := input_mlen; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_edwards25519sha512batch.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L31)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bd9152bd04129abf).

- [`crypto\crypto_sign_edwards25519sha512batch_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L1856)

  LCOV_EXCL_START

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [obsolete.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/crypto_sign/ed25519/ref10/obsolete.c#L13) · [crypto_sign_edwards25519sha512batch.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_809d4cb687597562).

- [`crypto\crypto_sign_edwards25519sha512batch_open`](../../docs/core_catalog/bindings/crypto.lm2#L3918)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_edwards25519sha512batch_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign_edwards25519sha512batch.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign_edwards25519sha512batch.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_067601e59ab7bcf8).

- [`crypto\crypto_sign_final_create`](../../docs/core_catalog/bindings/crypto.lm2#L5777)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_final_create(state := input_state; sig := input_sig; siglen_p := input_siglen_p; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c811036db2bdf5d0).

- [`crypto\crypto_sign_final_verify`](../../docs/core_catalog/bindings/crypto.lm2#L5761)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_final_verify(state := input_state; sig := input_sig; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_acab75be5cc25759).

- [`crypto\crypto_sign_init`](../../docs/core_catalog/bindings/crypto.lm2#L7969)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_init(state := input_state)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d47244f4a9a9459c).

- [`crypto\crypto_sign_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L1862)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec4aa024b096adb7).

- [`crypto\crypto_sign_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7649)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_messagebytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L46)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_353e847bfb09d589).

- [`crypto\crypto_sign_open`](../../docs/core_catalog/bindings/crypto.lm2#L3927)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_open(m := input_m; mlen_p := input_mlen_p; sm := input_sm; smlen := input_smlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f2eec9bf3d88508).

- [`crypto\crypto_sign_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6140)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L50)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_75239c7e6dfd8d2b).

- [`crypto\crypto_sign_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7654)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9d638df1f19722b).

- [`crypto\crypto_sign_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7659)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93cae8478e61b619).

- [`crypto\crypto_sign_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4450)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e08f7d33e339091).

- [`crypto\crypto_sign_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7664)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8e0dbffbcb135965).

- [`crypto\crypto_sign_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7669)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_sign.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_534ff95bdb5404a6).

- [`crypto\crypto_sign_update`](../../docs/core_catalog/bindings/crypto.lm2#L5747)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_update(state := input_state; m := input_m; mlen := input_mlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L88)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0baf56c99e9c5675).

- [`crypto\crypto_sign_verify_detached`](../../docs/core_catalog/bindings/crypto.lm2#L2514)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_sign_verify_detached(sig := input_sig; m := input_m; mlen := input_mlen; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_sign.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_sign.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_070adc1cf1742d75).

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

- [`crypto\crypto_scalarmult_ed25519`](../../docs/core_catalog/bindings/crypto.lm2#L3233)

  NOTE: Do not use the result of this function directly for key exchange.

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519(q := input_q; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_scalarmult_ed25519.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L21) · [crypto_scalarmult_ed25519.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a8be56e6988ce8d9).

- [`crypto\crypto_scalarmult_ed25519_base`](../../docs/core_catalog/bindings/crypto.lm2#L3569)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base(q := input_q; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_scalarmult_ed25519.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b524a891e1e09077).

- [`crypto\crypto_scalarmult_ed25519_base_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3575)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_base_noclamp(q := input_q; n := input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_scalarmult_ed25519.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8893937c329d29f).

- [`crypto\crypto_scalarmult_ed25519_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7450)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_scalarmult_ed25519.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L15)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_775d9a54866f5668).

- [`crypto\crypto_scalarmult_ed25519_noclamp`](../../docs/core_catalog/bindings/crypto.lm2#L3240)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_noclamp(q := input_q; n := input_n; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_scalarmult_ed25519.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_173817948c980ff9).

- [`crypto\crypto_scalarmult_ed25519_scalarbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7455)

  **Call shape:**

  ```lm2
  crypto\libsodium\crypto_scalarmult_ed25519_scalarbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_scalarmult_ed25519.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_scalarmult_ed25519.h#L19)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1bb96ad1865c21c7).

- [`crypto\crypto_sha512`](../../docs/core_catalog/bindings/crypto.lm2#L23687)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512(hash := input_hash; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:90](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e861f9254ba496e9).

- [`crypto\crypto_sha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L23963)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_final(ctx := input_ctx; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:89](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L89)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_a027cc20a641bf6a).

- [`crypto\crypto_sha512_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L23761)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac(hmac := input_hmac; key := input_key; key_size := input_key_size; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:100](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_cf86fd4fb260b8f1).

- [`crypto\crypto_sha512_hmac_final`](../../docs/core_catalog/bindings/crypto.lm2#L23999)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_final(ctx := input_ctx; hmac := input_hmac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:99](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_05e5221c2744eeae).

- [`crypto\crypto_sha512_hmac_init`](../../docs/core_catalog/bindings/crypto.lm2#L23976)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_init(ctx := input_ctx; key := input_key; key_size := input_key_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:95](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_0feee801d7e96315).

- [`crypto\crypto_sha512_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L23988)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_hmac_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:97](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L97)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_9d7fec1b59857b41).

- [`crypto\crypto_sha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L24231)

  SHA 512 -------

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:84](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L84) · [monocypher-ed25519.h:86](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L86)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_485f062d722ec821).

- [`crypto\crypto_sha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L23952)

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_sha512_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher-ed25519.h:87](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_6533ea3b35cd76ef).

- [`crypto\crypto_x25519_to_eddsa`](../../docs/core_catalog/bindings/crypto.lm2#L23545)

  Conversion to EdDSA

  **Call shape:**

  ```lm2
  crypto\monocypher\crypto_x25519_to_eddsa(eddsa := input_eddsa; x25519 := input_x25519)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [monocypher.h:198](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L198) · [monocypher.h:199](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L199)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_5ded4ce4c812af2e).

- [`crypto\mbedtls_lms_calculate_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17178)

  This function calculates an LMS public key from a LMS context that already contains a private key.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_calculate_public_key(ctx := input_ctx; priv_ctx := input_priv_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L371) · [lms.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8b4c0116dbc9f6c).

- [`crypto\mbedtls_lms_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L10955)

  This function exports an LMS public key from a LMS public context that already contains a public key.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_export_public_key(ctx := input_ctx; key := input_key; key_size := input_key_size; key_len := input_key_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L273) · [lms.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7e6cdaf59064ac3f).

- [`crypto\mbedtls_lms_generate_private_key`](../../docs/core_catalog/bindings/crypto.lm2#L17136)

  This function generates an LMS private key, and stores in into an LMS private context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_generate_private_key(ctx := input_ctx; type := input_type; otstype := input_otstype; f_rng := input_f_rng; p_rng := input_p_rng; seed := input_seed; seed_size := input_seed_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L340) · [lms.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25c5ee8003093d28).

- [`crypto\mbedtls_lms_import_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L17195)

  This function imports an LMS public key into a public LMS context.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_import_public_key(ctx := input_ctx; key := input_key; key_size := input_key_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L251) · [lms.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L270)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dc953e8d87dd72f).

- [`crypto\mbedtls_lms_private_free`](../../docs/core_catalog/bindings/crypto.lm2#L21334)

  This function uninitializes an LMS private context

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L332) · [lms.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77b463137e368745).

- [`crypto\mbedtls_lms_private_init`](../../docs/core_catalog/bindings/crypto.lm2#L21340)

  This function initializes an LMS private context

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_private_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L325) · [lms.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1a5997beae8ef7a3).

- [`crypto\mbedtls_lms_public_free`](../../docs/core_catalog/bindings/crypto.lm2#L21350)

  This function uninitializes an LMS public context

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L243) · [lms.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8ea7de770932be1).

- [`crypto\mbedtls_lms_public_init`](../../docs/core_catalog/bindings/crypto.lm2#L21356)

  This function initializes an LMS public context

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_public_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L235) · [lms.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L241)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f36194e9291824a1).

- [`crypto\mbedtls_lms_sign`](../../docs/core_catalog/bindings/crypto.lm2#L17163)

  This function creates a LMS signature, using a LMS context that contains unused private keys.

  **Result:** `0` on success.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_sign(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; msg := input_msg; msg_size := input_msg_size; sig := input_sig; sig_size := input_sig_size; sig_len := input_sig_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L392) · [lms.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_edd338d36a379db5).

- [`crypto\mbedtls_lms_verify`](../../docs/core_catalog/bindings/crypto.lm2#L10976)

  This function verifies a LMS signature, using a LMS context that contains a public key.

  **Result:** `0` on successful verification.
  A non-zero error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_lms_verify(ctx := input_ctx; msg := input_msg; msg_size := input_msg_size; sig := input_sig; sig_size := input_sig_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [lms.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L300) · [lms.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/lms.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_20a46d5fbf27924b).

- [`crypto\mbedtls_mpi_safe_cond_assign`](../../docs/core_catalog/bindings/crypto.lm2#L17477)

  Perform a safe conditional copy of MPI which doesn't reveal whether the condition was true or not.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_assign(X := input_X; Y := input_Y; assign := input_assign)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [bignum.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L316) · [bignum.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9591b3d5804a1a8).

- [`crypto\mbedtls_pk_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18250)

  Make signature, including padding if relevant.

  **Result:** 0 on success, or a specific error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign(ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_size := input_sig_size; sig_len := input_sig_len; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pk.h:820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L820) · [pk.h:852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L852)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ce172ca14aa133e4).

- [`crypto\mbedtls_pk_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13075)

  Make signature given a signature type.

  **Result:** 0 on success, or a specific error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_ext(pk_type := input_pk_type; ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_size := input_sig_size; sig_len := input_sig_len; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pk.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L857) · [pk.h:886](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0bf3a46353a49e4c).

- [`crypto\mbedtls_pk_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L18170)

  Restartable version of `mbedtls_pk_sign`()

  **Result:** See `mbedtls_pk_sign`().
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_pk_sign_restartable(ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hash_len := input_hash_len; sig := input_sig; sig_size := input_sig_size; sig_len := input_sig_len; f_rng := input_f_rng; p_rng := input_p_rng; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pk.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L894) · [pk.h:923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pk.h#L923)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8a45646325302d2).

- [`crypto\mbedtls_pkcs7_signed_data_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18288)

  Verification of PKCS #7 signature against a caller-supplied certificate.

  **Result:** 0 if the signature verifies, or a negative error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_data_verify(pkcs7 := input_pkcs7; cert := input_cert; data := input_data; datalen := input_datalen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pkcs7.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L176) · [pkcs7.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b646b5b8b994f287).

- [`crypto\mbedtls_pkcs7_signed_hash_verify`](../../docs/core_catalog/bindings/crypto.lm2#L18305)

  Verification of PKCS #7 signature against a caller-supplied certificate.

  **Result:** 0 if the signature verifies, or a negative error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs7_signed_hash_verify(pkcs7 := input_pkcs7; cert := input_cert; hash := input_hash; hashlen := input_hashlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [pkcs7.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L209) · [pkcs7.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs7.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_165ef04735ac06a9).

- [`crypto\mbedtls_rsa_pkcs1_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18788)

  This function performs a private RSA operation to sign a message digest using PKCS#1.

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_pkcs1_sign(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rsa.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L823) · [rsa.h:857](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L857)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b0e3359c402079f).

- [`crypto\mbedtls_rsa_rsassa_pkcs1_v15_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18808)

  This function performs a PKCS#1 v1.5 signature operation (RSASSA-PKCS1-v1_5-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pkcs1_v15_sign(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rsa.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L865) · [rsa.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L889)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77c46faeda6c458b).

- [`crypto\mbedtls_rsa_rsassa_pss_sign`](../../docs/core_catalog/bindings/crypto.lm2#L18827)

  This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rsa.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L950) · [rsa.h:991](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L991)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8760e18315731946).

- [`crypto\mbedtls_rsa_rsassa_pss_sign_ext`](../../docs/core_catalog/bindings/crypto.lm2#L18758)

  This function performs a PKCS#1 v2.1 PSS signature operation (RSASSA-PSS-SIGN).

  **Result:** `0` if the signing operation was successful.
  An `MBEDTLS_ERR_RSA_XXX` error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_rsa_rsassa_pss_sign_ext(ctx := input_ctx; f_rng := input_f_rng; p_rng := input_p_rng; md_alg := input_md_alg; hashlen := input_hashlen; hash := input_hash; saltlen := input_saltlen; sig := input_sig)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [rsa.h:898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L898) · [rsa.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/rsa.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a23a8823579791a).

### ECDSA signatures

An ECDSA context connects curve parameters, a key and the message hash.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `key`, `grp`, `gid`, `bits`, `d`, `Q`, `rs_ctx` | The ECDSA context/group selects the curve; d is the private scalar for sign, and Q is the public point for verify. A restart context retains work between steps. |
| `hash`, `hlen`, `buf`, `blen`, `md_alg`, `f_rng`, `p_rng`, `f_rng_blind`, `p_rng_blind` | The signature is computed for a completed hash; md_alg selects hashing in the deterministic scheme. RNG and blinding RNG take their associated states. |
| `r`, `s`, `sig`, `slen`, `sig_size` | Low-level sign/verify uses an MPI r/s pair; read/write_signature uses an encoded signature with length/capacity. |
| `der`, `der_len`, `der_size`, `raw`, `raw_size`, `raw_len` | DER/raw conversion reads the source and writes the target, with separate input size, output capacity and actual length. |

- [`crypto\mbedtls_ecdsa_can_do`](../../docs/core_catalog/bindings/crypto.lm2#L9859)

  This function checks whether a given group can be used for ECDSA.

  **Result:** `1` if the group can be used, `0` otherwise

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_can_do(gid := input_gid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L115) · [ecdsa.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0b17f78b1f5992b4).

- [`crypto\mbedtls_ecdsa_der_to_raw`](../../docs/core_catalog/bindings/crypto.lm2#L20560)

  Convert an ECDSA signature from DER ASN.1 format to raw format.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL if `raw_size`
  is too small or if `bits` is larger than the
  largest supported curve.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if the data in
  An `MBEDTLS_ERR_ASN1_xxx` error code if

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_der_to_raw(bits := input_bits; der := input_der; der_len := input_der_len; raw := input_raw; raw_size := input_raw_size; raw_len := input_raw_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_util.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L178) · [psa_util.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_db77b32522c81716).

- [`crypto\mbedtls_ecdsa_free`](../../docs/core_catalog/bindings/crypto.lm2#L21164)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [ecdsa.c:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L804) · [ecdsa.h:642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L642)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f853deb2e8076cf).

- [`crypto\mbedtls_ecdsa_from_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L15968)

  This function sets up an ECDSA context from an EC key pair.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_from_keypair(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L781) · [ecdsa.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L616)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a1adb12e3ba678f7).

- [`crypto\mbedtls_ecdsa_genkey`](../../docs/core_catalog/bindings/crypto.lm2#L16040)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [ecdsa.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L597) · [ecdsa.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L613)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_141e1902bb439490).

- [`crypto\mbedtls_ecdsa_init`](../../docs/core_catalog/bindings/crypto.lm2#L21170)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [ecdsa.c:796](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L796) · [ecdsa.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0959a065d2bc5b94).

- [`crypto\mbedtls_ecdsa_raw_to_der`](../../docs/core_catalog/bindings/crypto.lm2#L20587)

  Convert an ECDSA signature from raw format to DER ASN.1 format.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_BUF_TOO_SMALL if `der_size`
  is too small or if `bits` is larger than the
  largest supported curve.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if one of the
  numbers in the signature is 0.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_raw_to_der(bits := input_bits; raw := input_raw; raw_len := input_raw_len; der := input_der; der_size := input_der_size; der_len := input_der_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [psa_util.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L146) · [psa_util.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a1fbed4e22ae1dd).

- [`crypto\mbedtls_ecdsa_read_signature`](../../docs/core_catalog/bindings/crypto.lm2#L15993)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [ecdsa.c:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L691) · [ecdsa.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9c3c5b0aadc4e2ca).

- [`crypto\mbedtls_ecdsa_read_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16022)

  This function reads and verifies an ECDSA signature, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if signature is invalid.
  #MBEDTLS_ERR_ECP_SIG_LEN_MISMATCH if there is a valid
  signature in `sig`, but its length is less than `siglen.`
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_ERR_MPI_XXX`
  error code on failure for any other reason.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_read_signature_restartable(ctx := input_ctx; hash := input_hash; hlen := input_hlen; sig := input_sig; slen := input_slen; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L702) · [ecdsa.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_efa19559292f285b).

- [`crypto\mbedtls_ecdsa_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L21181)

  Free the components of a restart context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L831) · [ecdsa.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d54335d9d5f6c8a7).

- [`crypto\mbedtls_ecdsa_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L21187)

  Initialize a restart context.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_restart_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L817) · [ecdsa.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6e75b8ceb002aafd).

- [`crypto\mbedtls_ecdsa_sign`](../../docs/core_catalog/bindings/crypto.lm2#L16595)

  This function computes the ECDSA signature of a previously-hashed message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX`
  or `MBEDTLS_MPI_XXX` error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign(grp := input_grp; r := input_r; s := input_s; d := input_d; buf := input_buf; blen := input_blen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L125) · [ecdsa.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L162)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70bab30f4955b1d8).

- [`crypto\mbedtls_ecdsa_sign_det_ext`](../../docs/core_catalog/bindings/crypto.lm2#L16663)

  This function computes the ECDSA signature of a previously-hashed message, deterministic version.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_ext(grp := input_grp; r := input_r; s := input_s; d := input_d; buf := input_buf; blen := input_blen; md_alg := input_md_alg; f_rng_blind := input_f_rng_blind; p_rng_blind := input_p_rng_blind)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L167) · [ecdsa.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L207)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_df5e2bc4f6055e11).

- [`crypto\mbedtls_ecdsa_sign_det_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16631)

  This function computes the ECDSA signature of a previously-hashed message, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see \c
  mbedtls_ecp_set_max_ops().
  Another `MBEDTLS_ERR_ECP_XXX`, \c
  MBEDTLS_ERR_MPI_XXX or `MBEDTLS_ERR_ASN1_XXX`
  error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_det_restartable(grp := input_grp; r := input_r; s := input_s; d := input_d; buf := input_buf; blen := input_blen; md_alg := input_md_alg; f_rng_blind := input_f_rng_blind; p_rng_blind := input_p_rng_blind; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L286) · [ecdsa.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8410853f69de36e7).

- [`crypto\mbedtls_ecdsa_sign_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16701)

  This function computes the ECDSA signature of a previously-hashed message, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see \c
  mbedtls_ecp_set_max_ops().
  Another `MBEDTLS_ERR_ECP_XXX`, \c
  MBEDTLS_ERR_MPI_XXX or `MBEDTLS_ERR_ASN1_XXX`
  error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_sign_restartable(grp := input_grp; r := input_r; s := input_s; d := input_d; buf := input_buf; blen := input_blen; f_rng := input_f_rng; p_rng := input_p_rng; f_rng_blind := input_f_rng_blind; p_rng_blind := input_p_rng_blind; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L216) · [ecdsa.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e093ad92f6da291c).

- [`crypto\mbedtls_ecdsa_verify`](../../docs/core_catalog/bindings/crypto.lm2#L16318)

  This function verifies the ECDSA signature of a previously-hashed message.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify(grp := input_grp; buf := input_buf; blen := input_blen; Q := input_Q; r := input_r; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L584) · [ecdsa.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L345)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_aafd7febd64749d5).

- [`crypto\mbedtls_ecdsa_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16346)

  This function verifies the ECDSA signature of a previously-hashed message, in a restartable manner

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  An `MBEDTLS_ERR_ECP_XXX` or `MBEDTLS_MPI_XXX`
  error code on failure.

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_verify_restartable(grp := input_grp; buf := input_buf; blen := input_blen; Q := input_Q; r := input_r; s := input_s; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecdsa.c#L475) · [ecdsa.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d9cc34047b48395).

- [`crypto\mbedtls_ecdsa_write_signature`](../../docs/core_catalog/bindings/crypto.lm2#L16074)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [ecdsa.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L425) · [ecdsa.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fb7b3ec2a8d82e19).

- [`crypto\mbedtls_ecdsa_write_signature_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L16111)

  This function computes the ECDSA signature and writes it to a buffer, in a restartable way.

  **Result:** `0` on success.
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().
  Another `MBEDTLS_ERR_ECP_XXX`, `MBEDTLS_ERR_MPI_XXX` or

  **Call shape:**

  ```lm2
  crypto\mbedtls\mbedtls_ecdsa_write_signature_restartable(ctx := input_ctx; md_alg := input_md_alg; hash := input_hash; hlen := input_hlen; sig := input_sig; sig_size := input_sig_size; slen := input_slen; f_rng := input_f_rng; p_rng := input_p_rng; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [ecdsa.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L481) · [ecdsa.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecdsa.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fce0a87b317b5a9c).

### Signing messages and precomputed hashes

Different forms accept a whole message or a precomputed hash; the algorithm is explicit.

| Arguments | Purpose and use |
| --- | --- |
| `key`, `alg`, `operation` | Key is a PSA key ID, and alg selects the scheme. Operation stores interruptible sign/verify or incremental MAC state in the corresponding functions. |
| `input`, `input_length`, `hash`, `hash_length` | Sign/verify_message takes message bytes; sign/verify_hash takes a completed digest. Lengths are bytes. |
| `signature`, `signature_size`, `signature_length`, `mac`, `mac_size`, `mac_length` | Sign/finish writes a result with explicit capacity; verify reads a signature. Output length pointers receive the actual size. |

- [`crypto\psa_mac_sign_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20119)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [crypto.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1469) · [crypto.h:1514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1514)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_302d9355181427fb).

- [`crypto\psa_mac_sign_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20075)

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

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Source: [crypto.h:1315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1315) · [crypto.h:1373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6ae960f8bc813cac).

- [`crypto\psa_sign_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13250)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash(key := input_key; alg := input_alg; hash := input_hash; hash_length := input_hash_length; signature := input_signature; signature_size := input_signature_size; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:2971](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2971) · [crypto.h:3017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3017)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8bb76f84ec6d30e9).

- [`crypto\psa_sign_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21840)

  Abort a sign hash operation.

  **Result:** #PSA_SUCCESS
  The operation was aborted successfully.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash_abort(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4753) · [crypto.h:4790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4790)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69c49da692b31613).

- [`crypto\psa_sign_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L20422)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash_complete(operation := input_operation; signature := input_signature; signature_size := input_signature_size; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4660) · [crypto.h:4748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4748)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7b6fdd6c2f64a8c).

- [`crypto\psa_sign_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L9771)

  Get the number of ops that a hash signing operation has taken so far. If the operation has completed, then this will represent the number of ops required for the entire operation. After initialization or calling psa_sign_hash_interruptible_abort() on the operation, a value of 0 will be returned.

  **Result:** Number of ops that the operation has taken so
  far.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash_get_num_ops(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4528) · [crypto.h:4554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c39097a504378de3).

- [`crypto\psa_sign_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20656)

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash_interruptible_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_struct.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a560acf0821d733).

- [`crypto\psa_sign_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L20387)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_hash_start(operation := input_operation; key := input_key; alg := input_alg; hash := input_hash; hash_length := input_hash_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4584) · [crypto.h:4655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_867ffa6e3de19643).

- [`crypto\psa_sign_message`](../../docs/core_catalog/bindings/crypto.lm2#L13374)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_sign_message(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; signature := input_signature; signature_size := input_signature_size; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2854) · [crypto.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2912)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8e8c0e9c81efc16).

- [`crypto\psa_verify_message`](../../docs/core_catalog/bindings/crypto.lm2#L13466)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_message(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; signature := input_signature; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2920) · [crypto.h:2964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L2964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a28758fc64492e6).

- [`crypto\psa_verify_hash`](../../docs/core_catalog/bindings/crypto.lm2#L13405)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash(key := input_key; alg := input_alg; hash := input_hash; hash_length := input_hash_length; signature := input_signature; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:3025](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3025) · [crypto.h:3068](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3068)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c7817cb9c14792d5).

- [`crypto\psa_verify_hash_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21854)

  Abort a verify hash operation.

  **Result:** #PSA_SUCCESS
  The operation was aborted successfully.

  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash_abort(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4947) · [crypto.h:4984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_76191315bae09984).

- [`crypto\psa_verify_hash_complete`](../../docs/core_catalog/bindings/crypto.lm2#L21875)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash_complete(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4873) · [crypto.h:4944](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a907a2382f559583).

- [`crypto\psa_verify_hash_get_num_ops`](../../docs/core_catalog/bindings/crypto.lm2#L9786)

  Get the number of ops that a hash verification operation has taken so far. If the operation has completed, then this will represent the number of ops required for the entire operation. After initialization or calling \c psa_verify_hash_interruptible_abort() on the operation, a value of 0 will be returned.

  **Result:** Number of ops that the operation has taken so
  far.

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash_get_num_ops(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4557) · [crypto.h:4581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e821459eab8605d).

- [`crypto\psa_verify_hash_interruptible_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20664)

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash_interruptible_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [crypto_struct.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9ae587a4f4d3b72).

- [`crypto\psa_verify_hash_start`](../../docs/core_catalog/bindings/crypto.lm2#L20458)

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

  **Call shape:**

  ```lm2
  crypto\mbedtls\psa_verify_hash_start(operation := input_operation; key := input_key; alg := input_alg; hash := input_hash; hash_length := input_hash_length; signature := input_signature; signature_length := input_signature_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto.h:4793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4793) · [crypto.h:4867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4867)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7137050c5fcab21).

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
