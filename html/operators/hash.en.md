# Hashing

Hashing — the Apache APR-util, gb, SDL 3 and xxHash libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `hash`.

A hash provides a compact key for lookup and data comparison. A one-shot operation processes a complete array; streaming initializes state, accepts chunks through update and returns a result through final or digest. Seeded variants include that initial value in the computation.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L493) | Memory, strings, containers, files and system services. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L643) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| xxHash | [Help](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#example) | [Adapters](../../docs/core_catalog/bindings/hash.lm2#L722) | Fast noncryptographic checksums provide reproducible hashes of explicit byte spans. |

## Contents

- [Incremental hashing](#purpose-incremental)
- [Hash calculation](#purpose-hashes)
- [Representation and comparison](#purpose-representation)

<a id="purpose-incremental"></a>
## Incremental hashing

Initialize the selected algorithm’s state, feed chunks through update and obtain the result through final or digest.

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | XXH32 state; copying reads `src_state` and writes `dst_state`, while reset starts a new computation. |
| `input`, `length` | Next input-byte chunk and its length. |
| `seed`, `acc` | 32-bit seed and working accumulators initialized by `initAccs`. |

- [`hash\XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1772)

  Copies one `XXH32_state_t` to another.

  **Call shape [`XXH32_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1772):**

  ```lm2
  hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_state and `src_state` must not be `NULL` and must not overlap.

  pre:

  </details>

  **Implementation in header:** [xxhash.h:3242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3242) · [LMX adapter: hash.lm2:1765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1765)

  Source: [xxhash.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-680) · [LMX adapter: hash.lm2:1765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1765) · [xxhash.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-688) · [LMX adapter: hash.lm2:1765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1765)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f0ff099a1bef78b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:688 (xxhash_modern: XXH32_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-688) · [LMX adapter: hash.lm2:1765](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1765)

- [`hash\XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2745)

  Allocates an `XXH32_state_t`.

  **Result:** An allocated pointer of `XXH32_state_t` on success.
  `NULL` on failure.

  **Call shape [`XXH32_createState`](../../docs/core_catalog/bindings/hash.lm2#L2745):**

  ```lm2
  hash\xxhash_modern\XXH32_createState()
  ```

  <a id="worked-capi_5f5baa759e6ce78c"></a>
  **LMX example · `XXH32_createState`**

  Save the address returned by `XXH32_createState` and check it before accessing the data.

  ```lm2
  @hash\xxhash_modern\XXH_MALLOCF_XXH32_state_t: address := hash\xxhash_modern\XXH32_createState()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  note: Must be freed with XXH32_freeState().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3230) · [LMX adapter: hash.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2738)

  Source: [xxhash.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-656) · [LMX adapter: hash.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2738) · [xxhash.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-666) · [LMX adapter: hash.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2738)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5f5baa759e6ce78c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:666 (xxhash_modern: XXH32_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-666) · [LMX adapter: hash.lm2:2738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2738)

- [`hash\XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2775)

  Frees an `XXH32_state_t`.

  **Result:** `XXH_OK`.

  **Call shape [`XXH32_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2775):**

  ```lm2
  hash\xxhash_modern\XXH32_freeState(input_statePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: `statePtr` must be allocated with XXH32_createState().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3235) · [LMX adapter: hash.lm2:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2768)

  Source: [xxhash.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-667) · [LMX adapter: hash.lm2:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2768) · [xxhash.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-679) · [LMX adapter: hash.lm2:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2768)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_07a17da11114e842).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:679 (xxhash_modern: XXH32_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-679) · [LMX adapter: hash.lm2:2768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2768)

- [`hash\XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2346)

  Sets up the initial accumulator state for XXH32().

  **Call shape [`XXH32_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2346):**

  ```lm2
  hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
  ```

  **Implementation in header:** [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2339)

  Source: [xxhash.h:3016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3016) · [LMX adapter: hash.lm2:2339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2339) · [xxhash.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2339)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2ee85297ab4566e6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3021 (xxhash_modern: XXH32_initAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2339)

- [`hash\XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1744)

  Resets an `XXH32_state_t` to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH32_reset`](../../docs/core_catalog/bindings/hash.lm2#L1744):**

  ```lm2
  hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note: This function resets and seeds a state. Call it before `XXH32_update`().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3248) · [LMX adapter: hash.lm2:1735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1735)

  Source: [xxhash.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-690) · [LMX adapter: hash.lm2:1735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1735) · [xxhash.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-706) · [LMX adapter: hash.lm2:1735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1735)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7ed9c99e4054dc25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:706 (xxhash_modern: XXH32_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-706) · [LMX adapter: hash.lm2:1735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1735)

- [`hash\XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1760)

  Consumes a block of `input` to an `XXH32_state_t`.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH32_update`](../../docs/core_catalog/bindings/hash.lm2#L1760):**

  ```lm2
  hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  note: Call this to incrementally consume blocks of data.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3259) · [LMX adapter: hash.lm2:1749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1749)

  Source: [xxhash.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-708) · [LMX adapter: hash.lm2:1749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1749) · [xxhash.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-729) · [LMX adapter: hash.lm2:1749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1749)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_afd807ac54ad629a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:729 (xxhash_modern: XXH32_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-729) · [LMX adapter: hash.lm2:1749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1749)

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `state`, `dst_state`, `src_state` | Streaming XXH3 state; reset starts computation, update adds input, and copy reads the source and updates the destination. |
| `input`, `length`, `len` | Next input range and byte length. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-bit seed or input secret of at least `XXH3_SECRET_SIZE_MIN` bytes. After reset-with-secret, keep its storage alive throughout state use. |
| `f_acc`, `f_scramble` | XXH3 accumulation/scrambling functions selecting the update implementation. |

- [`hash\XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2809)

  Resets an `XXH3_state_t` to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_128bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2809):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  - This function resets `statePtr` and generate a secret with default parameters.
  - Call it before `XXH3_128bits_update`().
  - Digest will be equivalent to `XXH3_128bits()`.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:7343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7343) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

  Source: [xxhash.h:1462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1462) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802) · [xxhash.h:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1480) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c295a4eb7bfa9f71).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1480 (xxhash_modern: XXH3_128bits_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1480) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

- [`hash\XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1877)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  `secret` is referenced, it _must outlive_ the hash streaming session.
  Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
  and the quality of produced hash values depends on secret's entropy
  (secret's content should look like a bunch of random bytes).
  When in doubt about the randomness of a candidate `secret`,
  consider employing `XXH3_generateSecret()` instead (see below).

  **Call shape [`XXH3_128bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1877):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:7350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7350) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

  Source: [xxhash.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1502) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862) · [xxhash.h:1524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1524) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_32669b2540cba4e5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1524 (xxhash_modern: XXH3_128bits_reset_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1524) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

- [`hash\XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1919)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_128bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1919):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: XXH3_64bits_withSecretandSeed(). Contract is identical.

  Note: there was a bug in an earlier version of this function (<= v0.8.2)
  that would make it generate an incorrect hash value
  when `seed` == 0 and `length` < XXH3_MIDSIZE_MAX
  and `secret` is different from XXH3_generateSecret_fromSeed().
  As stated in the contract, the correct hash result must be
  the same as XXH3_128bits_withSeed() when `length` <= XXH3_MIDSIZE_MAX.
  Results generated by this older version are wrong, hence not comparable.

  </details>

  **Implementation in header:** [xxhash.h:7364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7364) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

  Source: [xxhash.h:2019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2019) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906) · [xxhash.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2041) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_beda811d0ec6b580).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2041 (xxhash_modern: XXH3_128bits_reset_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2041) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

- [`hash\XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1813)

  Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_128bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1813):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  - This function resets `statePtr` and generate a secret from `seed`.
  - Call it before `XXH3_128bits_update`().
  - Digest will be equivalent to `XXH3_128bits_withSeed()`.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:7357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7357) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

  Source: [xxhash.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1482) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804) · [xxhash.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1501) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c950430659a45a49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1501 (xxhash_modern: XXH3_128bits_reset_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1501) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

- [`hash\XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1849)

  Consumes a block of `input` to an `XXH3_state_t`.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_128bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1849):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Call this to incrementally consume blocks of data.

  statePtr must not be `NULL`.

  pre:
  note:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  </details>

  **Implementation in header:** [xxhash.h:7371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7371) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

  Source: [xxhash.h:1526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1526) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838) · [xxhash.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1547) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4eda636f720c2859).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1547 (xxhash_modern: XXH3_128bits_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1547) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

- [`hash\XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2816)

  Resets an `XXH3_state_t` to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_64bits_reset`](../../docs/core_catalog/bindings/hash.lm2#L2816):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
  ```

  <a id="worked-capi_e1a146a1d437ea73"></a>
  **LMX example · `XXH3_64bits_reset`**

  Collect the inputs of `XXH3_64bits_reset` in one method description.

  ```lm2
  ReadXXH364bitsReset:
      @hash\xxhash_modern\XXH_NOESCAPE_XXH3_state_t: statePtr
      return: hash\xxhash_modern\XXH_errorcode
      run:
          return: hash\xxhash_modern\XXH3_64bits_reset(statePtr)
  ```

  Calling `run` yields a `XXH_errorcode` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  - This function resets `statePtr` and generate a secret with default parameters.
  - Call this function before `XXH3_64bits_update`().
  - Digest will be equivalent to `XXH3_64bits()`.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:6637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6637) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

  Source: [xxhash.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1250) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802) · [xxhash.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1269) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e1a146a1d437ea73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1269 (xxhash_modern: XXH3_64bits_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1269) · [LMX adapter: hash.lm2:2802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2802)

- [`hash\XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1886)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_64bits_reset_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1886):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  `secret` is referenced, it _must outlive_ the hash streaming session.

  Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
  and the quality of produced hash values depends on secret's entropy
  (secret's content should look like a bunch of random bytes).
  When in doubt about the randomness of a candidate `secret`,
  consider employing `XXH3_generateSecret()` instead (see below).

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:6646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6646) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

  Source: [xxhash.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1293) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862) · [xxhash.h:1317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1317) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9d193616e3617606).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1317 (xxhash_modern: XXH3_64bits_reset_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1317) · [LMX adapter: hash.lm2:1862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1862)

- [`hash\XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1929)

  Resets an `XXH3_state_t` with secret data to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_64bits_reset_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L1929):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: XXH3_64bits_withSecretandSeed(). Contract is identical.

  </details>

  **Implementation in header:** [xxhash.h:6669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6669) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

  Source: [xxhash.h:2001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2001) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906) · [xxhash.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2015) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9ee0059ba486dbb0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2015 (xxhash_modern: XXH3_64bits_reset_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2015) · [LMX adapter: hash.lm2:1906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1906)

- [`hash\XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1821)

  Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_64bits_reset_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1821):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  - This function resets `statePtr` and generate a secret from `seed`.
  - Call this function before `XXH3_64bits_update`().
  - Digest will be equivalent to `XXH3_64bits_withSeed()`.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:6657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6657) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

  Source: [xxhash.h:1271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1271) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804) · [xxhash.h:1291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1291) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7275c9571c507885).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1291 (xxhash_modern: XXH3_64bits_reset_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1291) · [LMX adapter: hash.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1804)

- [`hash\XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1858)

  Consumes a block of `input` to an `XXH3_state_t`.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_64bits_update`](../../docs/core_catalog/bindings/hash.lm2#L1858):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  note: Call this to incrementally consume blocks of data.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:6833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6833) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

  Source: [xxhash.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1319) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838) · [xxhash.h:1340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1340) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9e4f9a416fc81057).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1340 (xxhash_modern: XXH3_64bits_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1340) · [LMX adapter: hash.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1838)

- [`hash\XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1833)

  Copies one `XXH3_state_t` to another.

  **Call shape [`XXH3_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1833):**

  ```lm2
  hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_state and `src_state` must not be `NULL` and must not overlap.

  pre:

  </details>

  **Implementation in header:** [xxhash.h:6603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6603) · [LMX adapter: hash.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1826)

  Source: [xxhash.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1240) · [LMX adapter: hash.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1826) · [xxhash.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1248) · [LMX adapter: hash.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1826)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4653973ef0bd52e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1248 (xxhash_modern: XXH3_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1248) · [LMX adapter: hash.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1826)

- [`hash\XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2753)

  **Call shape [`XXH3_createState`](../../docs/core_catalog/bindings/hash.lm2#L2753):**

  ```lm2
  hash\xxhash_modern\XXH3_createState()
  ```

  **Implementation in header:** [xxhash.h:6575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6575) · [LMX adapter: hash.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2748)

  Source: [xxhash.h:1237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1237) · [LMX adapter: hash.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2748)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1a9533d99101ec50).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1237 (xxhash_modern: XXH3_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1237) · [LMX adapter: hash.lm2:2748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2748)

- [`hash\XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2785)

  **Call shape [`XXH3_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2785):**

  ```lm2
  hash\xxhash_modern\XXH3_freeState(input_statePtr)
  ```

  **Implementation in header:** [xxhash.h:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6595) · [LMX adapter: hash.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2780)

  Source: [xxhash.h:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1238) · [LMX adapter: hash.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2780) · [xxhash.h:6587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6587) · [LMX adapter: hash.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2780)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_06463f115aee73fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1238 (xxhash_modern: XXH3_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1238) · [LMX adapter: hash.lm2:2780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2780)

- [`hash\XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1339)

  This function accepts f_acc and f_scramble as function pointers, making it possible to implement multiple variants with different acc & scramble stages. This is notably useful to implement multiple vector variants with different intrinsics.

  **Call shape [`XXH3_update`](../../docs/core_catalog/bindings/hash.lm2#L1339):**

  ```lm2
  hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
  ```

  **Implementation in header:** [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1322)

  Source: [xxhash.h:6737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6737) · [LMX adapter: hash.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1322) · [xxhash.h:6742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1322)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7e40c7143c800e01).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6742 (xxhash_modern: XXH3_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1322)

- [`hash\XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1901)

  Both XXH3_64bits_update and XXH3_128bits_update use this routine.

  **Call shape [`XXH3_update_regular`](../../docs/core_catalog/bindings/hash.lm2#L1901):**

  ```lm2
  hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
  ```

  **Implementation in header:** [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1890)

  Source: [xxhash.h:6821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6821) · [LMX adapter: hash.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1890) · [xxhash.h:6825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1890)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_91f925b5ad5e4c93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6825 (xxhash_modern: XXH3_update_regular)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1890)

### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `statePtr`, `dst_state`, `src_state` | XXH64 state; copying reads `src_state` and writes `dst_state`, while reset starts a new computation. |
| `input`, `length` | Next input-byte chunk and its length. |
| `seed`, `acc` | 64-bit seed and working accumulators initialized by `initAccs`. |
| `hash`, `ptr`, `len`, `align` | For `finalize`: partial hash, input tail, byte length and memory-alignment mode. |

- [`hash\XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1983)

  Copies one `XXH64_state_t` to another.

  **Call shape [`XXH64_copyState`](../../docs/core_catalog/bindings/hash.lm2#L1983):**

  ```lm2
  hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst_state and `src_state` must not be `NULL` and must not overlap.

  pre:

  </details>

  **Implementation in header:** [xxhash.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3739) · [LMX adapter: hash.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1976)

  Source: [xxhash.h:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-946) · [LMX adapter: hash.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1976) · [xxhash.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-954) · [LMX adapter: hash.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1976)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f50f353f7d790d74).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:954 (xxhash_modern: XXH64_copyState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-954) · [LMX adapter: hash.lm2:1976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1976)

- [`hash\XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2763)

  Allocates an `XXH64_state_t`.

  **Result:** An allocated pointer of `XXH64_state_t` on success.
  `NULL` on failure.

  **Call shape [`XXH64_createState`](../../docs/core_catalog/bindings/hash.lm2#L2763):**

  ```lm2
  hash\xxhash_modern\XXH64_createState()
  ```

  <a id="worked-capi_ad37dd8a3a733aff"></a>
  **LMX example · `XXH64_createState`**

  Save the address returned by `XXH64_createState` and check it before accessing the data.

  ```lm2
  @hash\xxhash_modern\XXH_MALLOCF_XXH64_state_t: address := hash\xxhash_modern\XXH64_createState()
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  note: Must be freed with XXH64_freeState().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3727) · [LMX adapter: hash.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2756)

  Source: [xxhash.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-921) · [LMX adapter: hash.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2756) · [xxhash.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-931) · [LMX adapter: hash.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2756)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ad37dd8a3a733aff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:931 (xxhash_modern: XXH64_createState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-931) · [LMX adapter: hash.lm2:2756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2756)

- [`hash\XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2724)

  Processes the last 0-31 bytes of `ptr.`

  **Result:** The finalized hash

  **Call shape [`XXH64_finalize`](../../docs/core_catalog/bindings/hash.lm2#L2724):**

  ```lm2
  hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There may be up to 31 bytes remaining to consume from the input.
  This final stage will digest them to ensure that all input bytes are present
  in the final mix.

  see: XXH32_finalize().

  </details>

  **Implementation in header:** [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2711)

  Source: [xxhash.h:3622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3622) · [LMX adapter: hash.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2711) · [xxhash.h:3638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2711)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6466829dba2afc95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3638 (xxhash_modern: XXH64_finalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2711)

- [`hash\XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2797)

  Frees an `XXH64_state_t`.

  **Result:** `XXH_OK`.

  **Call shape [`XXH64_freeState`](../../docs/core_catalog/bindings/hash.lm2#L2797):**

  ```lm2
  hash\xxhash_modern\XXH64_freeState(input_statePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: `statePtr` must be allocated with XXH64_createState().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3732) · [LMX adapter: hash.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2790)

  Source: [xxhash.h:933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-933) · [LMX adapter: hash.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2790) · [xxhash.h:944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-944) · [LMX adapter: hash.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2790)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c6cd13b317a9dea6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:944 (xxhash_modern: XXH64_freeState)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-944) · [LMX adapter: hash.lm2:2790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2790)

- [`hash\XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2358)

  Sets up the initial accumulator state for XXH64().

  **Call shape [`XXH64_initAccs`](../../docs/core_catalog/bindings/hash.lm2#L2358):**

  ```lm2
  hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
  ```

  **Implementation in header:** [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2351)

  Source: [xxhash.h:3543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3543) · [LMX adapter: hash.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2351) · [xxhash.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2351)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7ed2d2c8ea97a947).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3548 (xxhash_modern: XXH64_initAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2351)

- [`hash\XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1955)

  Resets an `XXH64_state_t` to begin a new hash.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH64_reset`](../../docs/core_catalog/bindings/hash.lm2#L1955):**

  ```lm2
  hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note: This function resets and seeds a state. Call it before `XXH64_update`().

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3745) · [LMX adapter: hash.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1946)

  Source: [xxhash.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-956) · [LMX adapter: hash.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1946) · [xxhash.h:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-972) · [LMX adapter: hash.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1946)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e70bc7022925e138).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:972 (xxhash_modern: XXH64_reset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-972) · [LMX adapter: hash.lm2:1946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1946)

- [`hash\XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1971)

  Consumes a block of `input` to an `XXH64_state_t`.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH64_update`](../../docs/core_catalog/bindings/hash.lm2#L1971):**

  ```lm2
  hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  note: Call this to incrementally consume blocks of data.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3755) · [LMX adapter: hash.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1960)

  Source: [xxhash.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-974) · [LMX adapter: hash.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1960) · [xxhash.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-995) · [LMX adapter: hash.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1960)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_33d0039e2448633a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:995 (xxhash_modern: XXH64_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-995) · [LMX adapter: hash.lm2:1960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1960)

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

| Arguments | Meaning and use |
| --- | --- |
| `context` | MD4, MD5 or SHA-1 state: init prepares it, update adds a chunk and final completes the computation. |
| `input`, `inputLen` | Input bytes and count; SHA-1 `update_binary` reads them without character-set conversion. |
| `digest` | Hash output: 16 bytes for MD4/MD5 or 20 bytes for SHA-1. |
| `xlate` | Prepared character-set conversion attached to the MD4 context. |

- [`hash\md4_final`](../../docs/core_catalog/bindings/hash.lm2#L319)

  MD4 finalization. Ends an MD4 message-digest operation, writing the message digest and zeroing the context

  **Call shape [`apr_md4_final`](../../docs/core_catalog/bindings/hash.lm2#L319):**

  ```lm2
  hash\apr_util\md4_final(input_digest input_context)
  ```

  **C implementation:** [apr_md4.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-246)

  Source: [apr_md4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-110) · [LMX adapter: hash.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-311) · [apr_md4.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-116) · [LMX adapter: hash.lm2:311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-311)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14fdb0e8c57c6028).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_init`](../../docs/core_catalog/bindings/hash.lm2#L423)

  MD4 Initialize. Begins an MD4 operation, writing a new context.

  **Call shape [`apr_md4_init`](../../docs/core_catalog/bindings/hash.lm2#L423):**

  ```lm2
  hash\apr_util\md4_init(input_context)
  ```

  <a id="worked-capi_c98dc22cfc652bad"></a>
  **LMX example · `apr_md4_init`**

  Call `md4_init` once and compare the status with the one expected for this case.

  ```lm2
  hash\apr_util\apr_status_t: observed := hash\apr_util\md4_init(context)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_md4.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-114)

  Source: [apr_md4.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-80) · [LMX adapter: hash.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-417) · [apr_md4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-84) · [LMX adapter: hash.lm2:417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-417)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c98dc22cfc652bad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_update`](../../docs/core_catalog/bindings/hash.lm2#L219)

  MD4 block update operation. Continue an MD4 message-digest operation, processing another message block, and updating the context.

  **Call shape [`apr_md4_update`](../../docs/core_catalog/bindings/hash.lm2#L219):**

  ```lm2
  hash\apr_util\md4_update(input_context input_input input_inputLen)
  ```

  **C implementation:** [apr_md4.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-160)

  Source: [apr_md4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-99) · [LMX adapter: hash.lm2:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-208) · [apr_md4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-106) · [LMX adapter: hash.lm2:208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-208)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_55407dfe1f9da87b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_final`](../../docs/core_catalog/bindings/hash.lm2#L347)

  MD5 finalization. Ends an MD5 message-digest operation, writing the message digest and zeroing the context

  **Call shape [`apr_md5_final`](../../docs/core_catalog/bindings/hash.lm2#L347):**

  ```lm2
  hash\apr_util\md5_final(input_digest input_context)
  ```

  **C implementation:** [apr_md5.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-288)

  Source: [apr_md5.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-113) · [LMX adapter: hash.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-339) · [apr_md5.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-119) · [LMX adapter: hash.lm2:339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-339)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a44d7ef737ab2cb6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_init`](../../docs/core_catalog/bindings/hash.lm2#L434)

  MD5 Initialize. Begins an MD5 operation, writing a new context.

  **Call shape [`apr_md5_init`](../../docs/core_catalog/bindings/hash.lm2#L434):**

  ```lm2
  hash\apr_util\md5_init(input_context)
  ```

  **C implementation:** [apr_md5.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-145)

  Source: [apr_md5.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-87) · [LMX adapter: hash.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-428) · [apr_md5.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-91) · [LMX adapter: hash.lm2:428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-428)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cb9b413e34888401).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_update`](../../docs/core_catalog/bindings/hash.lm2#L249)

  MD5 block update operation. Continue an MD5 message-digest operation, processing another message block, and updating the context.

  **Call shape [`apr_md5_update`](../../docs/core_catalog/bindings/hash.lm2#L249):**

  ```lm2
  hash\apr_util\md5_update(input_context input_input input_inputLen)
  ```

  **C implementation:** [apr_md5.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-278)

  Source: [apr_md5.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-102) · [LMX adapter: hash.lm2:238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-238) · [apr_md5.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-109) · [LMX adapter: hash.lm2:238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-238)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f3ad172afc5d1165).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L359)

  Finish computing the SHA digest

  **Call shape [`apr_sha1_final`](../../docs/core_catalog/bindings/hash.lm2#L359):**

  ```lm2
  hash\apr_util\sha1_final(input_digest input_context)
  ```

  **C implementation:** [apr_sha1.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-313)

  Source: [apr_sha1.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-109) · [LMX adapter: hash.lm2:352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-352) · [apr_sha1.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-114) · [LMX adapter: hash.lm2:352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b728ed9a844c0ca4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L444)

  Initialize the SHA digest

  **Call shape [`apr_sha1_init`](../../docs/core_catalog/bindings/hash.lm2#L444):**

  ```lm2
  hash\apr_util\sha1_init(input_context)
  ```

  **C implementation:** [apr_sha1.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-206)

  Source: [apr_sha1.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-84) · [LMX adapter: hash.lm2:439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-439) · [apr_sha1.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-88) · [LMX adapter: hash.lm2:439](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-439)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_9c1da02650e06b80).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L277)

  Update the SHA digest

  **Call shape [`apr_sha1_update`](../../docs/core_catalog/bindings/hash.lm2#L277):**

  ```lm2
  hash\apr_util\sha1_update(input_context input_input input_inputLen)
  ```

  **C implementation:** [apr_sha1.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-259)

  Source: [apr_sha1.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-90) · [LMX adapter: hash.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-268) · [apr_sha1.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-96) · [LMX adapter: hash.lm2:268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-268)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f2de77e29514fb87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L291)

  Update the SHA digest with binary data

  **Call shape [`apr_sha1_update_binary`](../../docs/core_catalog/bindings/hash.lm2#L291):**

  ```lm2
  hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
  ```

  **C implementation:** [apr_sha1.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-220)

  Source: [apr_sha1.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-99) · [LMX adapter: hash.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-282) · [apr_sha1.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-105) · [LMX adapter: hash.lm2:282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f73327a5e4540cbf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L233)

  MDr4 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

  **Call shape [`apr_md4_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L233):**

  ```lm2
  hash\apr_util\md4_set_xlate(input_context input_xlate)
  ```

  **C implementation:** [apr_md4.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-136)

  Source: [apr_md4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-87) · [LMX adapter: hash.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-224) · [apr_md4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-93) · [LMX adapter: hash.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3b3cf4cec83b1962).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="purpose-hashes"></a>
## Hash calculation

One-shot functions accept the complete input. Supporting steps and instruction-set variants are grouped separately.

### Checksums and result representation

Supporting operations compute a check value or convert an existing result to the needed representation.

| Arguments | Meaning and use |
| --- | --- |
| `data`, `input`, `src`, `len`, `inputLen`, `crc`, `seed` | Input data and byte length. `crc` is the initial/previous CRC value; `seed` initializes MurmurHash. |
| `digest`, `context`, `xlate` | `digest` receives 16 MD4/MD5 bytes; `context/xlate` attach character-set conversion to MD5 state. |
| `pw`, `password`, `passwd`, `clear`, `hash` | Input password; `password_validate` uses `hash` as the stored encoded value. `sha1_base64` reads `len` bytes from `clear`. |
| `salt`, `salt_len`, `count`, `result`, `nbytes`, `out`, `out_len` | Salt and encoded-password output. For bcrypt, `count` is the cost parameter 4…31, `salt_len ≥ 16` and `out_len ≥ 61` bytes. `nbytes` is MD5-result capacity; SipHash-auth writes 8 bytes to `out`. |
| `key`, `c`, `d` | 16-byte SipHash key; compression/finalization round counts. The 24/48 variants fix these counts. |
| `ptr`, `a`, `b`, `lhs`, `rhs`, `acc`, `val` | Source address and vector values for xxHash helper instructions; multiply-accumulate adds products to the `acc` value, and `revb` reorders the bytes of vector `val`. |
| `v64`, `shift` | 64-bit value and bit count: `xorshift64` returns `v64 XOR (v64 >> shift)`. |

- [`hash\crc16`](../../docs/core_catalog/bindings/hash.lm2#L681)

  Calculate a CRC-16 value.

  **Result:** a CRC-16 checksum value of all blocks in the data set.

  **Call shape [`SDL_crc16`](../../docs/core_catalog/bindings/hash.lm2#L681):**

  ```lm2
  hash\sdl\crc16(input_crc input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  This function can be called multiple times, to stream data to be
  checksummed in blocks. Each call must provide the previous CRC-16 return
  value to be updated with the next block. The first call to this function
  for a set of blocks should pass in a zero CRC value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_crc16.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc16.c&lang=en#line-44)

  Source: [SDL_stdinc.h:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2419) · [LMX adapter: hash.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-670) · [SDL_stdinc.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2438) · [LMX adapter: hash.lm2:670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-670)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e67165b01fdd7123).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_crc16](https://wiki.libsdl.org/SDL3/SDL_crc16) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\sdl\crc32`](../../docs/core_catalog/bindings/hash.lm2#L697)

  Calculate a CRC-32 value.

  **Result:** a CRC-32 checksum value of all blocks in the data set.

  **Call shape [`SDL_crc32`](../../docs/core_catalog/bindings/hash.lm2#L697):**

  ```lm2
  hash\sdl\crc32(input_crc input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://en.wikipedia.org/wiki/Cyclic_redundancy_check

  This function can be called multiple times, to stream data to be
  checksummed in blocks. Each call must provide the previous CRC-32 return
  value to be updated with the next block. The first call to this function
  for a set of blocks should pass in a zero CRC value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_crc32.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_crc32.c&lang=en#line-42)

  Source: [SDL_stdinc.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2440) · [LMX adapter: hash.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-686) · [SDL_stdinc.h:2459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2459) · [LMX adapter: hash.lm2:686](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-686)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3c67f571e9728a59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_crc32](https://wiki.libsdl.org/SDL3/SDL_crc32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L713)

  Calculate a 32-bit MurmurHash3 value for a block of data.

  **Result:** a Murmur3 32-bit hash value.

  **Call shape [`SDL_murmur3_32`](../../docs/core_catalog/bindings/hash.lm2#L713):**

  ```lm2
  hash\sdl\murmur3_32(input_data input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  https://en.wikipedia.org/wiki/MurmurHash

  A seed may be specified, which changes the final results consistently, but
  this does not work like SDL_crc16 and SDL_crc32: you can't feed a previous
  result from this function back into itself as the next seed value to
  calculate a hash in chunks; it won't produce the same hash as it would if
  the same data was provided in a single call.

  If you aren't sure what to provide for a seed, zero is fine. Murmur3 is not
  cryptographically secure, so it shouldn't be used for hashing top-secret
  data.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_murmur3.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_murmur3.c&lang=en#line-35)

  Source: [SDL_stdinc.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2461) · [LMX adapter: hash.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-702) · [SDL_stdinc.h:2485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2485) · [LMX adapter: hash.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_43cd7e28c7b3963c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_murmur3_32](https://wiki.libsdl.org/SDL3/SDL_murmur3_32) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`hash\XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1264)

  Performs an unaligned vector load and byte swaps it on big endian.

  **Call shape [`XXH_vec_loadu`](../../docs/core_catalog/bindings/hash.lm2#L1264):**

  ```lm2
  hash\xxhash_modern\XXH_vec_loadu(input_ptr)
  ```

  **Implementation in header:** [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1258)

  Source: [xxhash.h:4318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4318) · [LMX adapter: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1258) · [xxhash.h:4321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1258)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_15cbd2784a41bcd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4321 (xxhash_modern: XXH_vec_loadu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1258)

- [`hash\XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L3041)

  **Call shape [`XXH_vec_mule`](../../docs/core_catalog/bindings/hash.lm2#L3041):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mule(input_a input_b)
  ```

  **Implementation in header:** [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

  Source: [xxhash.h:4355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_cc39d506f9a17030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4355 (xxhash_modern: XXH_vec_mule)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

- [`hash\XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3048)

  Adapted from https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

  **Call shape [`XXH_vec_mulo`](../../docs/core_catalog/bindings/hash.lm2#L3048):**

  ```lm2
  hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
  ```

  **Implementation in header:** [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

  Source: [xxhash.h:4348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4348) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035) · [xxhash.h:4349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_dd9e7909556c6d06).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4349 (xxhash_modern: XXH_vec_mulo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:3035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3035)

- [`hash\XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3121)

  A polyfill for POWER9's vec_revb().

  **Call shape [`XXH_vec_revb`](../../docs/core_catalog/bindings/hash.lm2#L3121):**

  ```lm2
  hash\xxhash_modern\XXH_vec_revb(input_val)
  ```

  **Implementation in header:** [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3115)

  Source: [xxhash.h:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4306) · [LMX adapter: hash.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3115) · [xxhash.h:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3115)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_707a0b2461c70f17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4309 (xxhash_modern: XXH_vec_revb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:3115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3115)

- [`hash\XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2735)

  Obtains the xxHash version.

  **Result:** `XXH_VERSION_NUMBER` of the invoked library.

  **Call shape [`XXH_versionNumber`](../../docs/core_catalog/bindings/hash.lm2#L2735):**

  ```lm2
  hash\xxhash_modern\XXH_versionNumber()
  ```

  <a id="worked-capi_040781edb2982009"></a>
  **LMX example · `XXH_versionNumber`**

  Collect the inputs of `XXH_versionNumber` in one method description.

  ```lm2
  ReadXXHVersionNumber:
      return: hash\xxhash_modern\XXH_CONSTF_unsigned
      run:
          return: hash\xxhash_modern\XXH_versionNumber()
  ```

  Calling `run` yields a `XXH_CONSTF_unsigned` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  This is mostly useful when xxHash is compiled as a shared library,
  since the returned value comes from the library, as opposed to header file.

  </details>

  **Implementation in header:** [xxhash.h:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2907) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2728)

  Source: [xxhash.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-555) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2728) · [xxhash.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-563) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2728)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_040781edb2982009).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:563 (xxhash_modern: XXH_versionNumber)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-563) · [LMX adapter: hash.lm2:2728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2728)

- [`hash\XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1254)

  `vld1q_u64` but faster and alignment-safe.

  **Call shape [`XXH_vld1q_u64`](../../docs/core_catalog/bindings/hash.lm2#L1254):**

  ```lm2
  hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On AArch64, unaligned access is always safe, but on ARMv7-a, it is only
  *conditionally* safe (`vld1` has an alignment bit like `movdq[ua]` in x86).

  GCC for AArch64 sees `vld1q_u8` as an intrinsic instead of a load, so it
  prohibits load-store optimizations. Therefore, a direct dereference is used.

  Otherwise, `vld1q_u8` is used with `vreinterpretq_u8_u64` to do a safe
  unaligned load.

  </details>

  **Implementation in header — source variants:** [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1248) · [xxhash.h:4153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4153) · [LMX adapter: hash.lm2:1248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1248)

  Source: [xxhash.h:4134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4134) · [LMX adapter: hash.lm2:1248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1248) · [xxhash.h:4148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1248)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6dd2b3652beba0d0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4148 (xxhash_modern: XXH_vld1q_u64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1248)

- [`hash\XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2372)

  XXH_vmlal_low_u32 Assume the compiler converts this to vmlal_high_u32 on aarch64

  **Call shape [`XXH_vmlal_high_u32`](../../docs/core_catalog/bindings/hash.lm2#L2372):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
  ```

  **Implementation in header — source variants:** [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363) · [xxhash.h:4191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4191) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

  Source: [xxhash.h:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4188) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363) · [xxhash.h:4176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0c78c5dff01fe1c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4176 (xxhash_modern: XXH_vmlal_high_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

- [`hash\XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2380)

  `vmlal_u32` on low and high halves of a vector.

  **Call shape [`XXH_vmlal_low_u32`](../../docs/core_catalog/bindings/hash.lm2#L2380):**

  ```lm2
  hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a workaround for AArch64 GCC < 11 which implemented arm_neon.h with
  inline assembly and were therefore incapable of merging the `vget_{low, high}_u32`
  with `vmlal_u32`.

  </details>

  **Implementation in header — source variants:** [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363) · [xxhash.h:4184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4184) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

  Source: [xxhash.h:4159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4159) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363) · [xxhash.h:4169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d326d9fed76989a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4169 (xxhash_modern: XXH_vmlal_low_u32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2363)

- [`hash\XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2620)

  Seems to produce slightly better code on GCC for some reason.

  **Call shape [`XXH_xorshift64`](../../docs/core_catalog/bindings/hash.lm2#L2620):**

  ```lm2
  hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
  ```

  **Implementation in header:** [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2612)

  Source: [xxhash.h:4617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4617) · [LMX adapter: hash.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2612) · [xxhash.h:4618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2612)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_158afc6641faedb2).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4618 (xxhash_modern: XXH_xorshift64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2612)

- [`hash\bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L156)

  Encode a password using the bcrypt algorithm

  **Call shape [`apr_bcrypt_encode`](../../docs/core_catalog/bindings/hash.lm2#L156):**

  ```lm2
  hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
  ```

  **C implementation:** [apr_passwd.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-302)

  Source: [apr_md5.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-142) · [LMX adapter: hash.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-140) · [apr_md5.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-151) · [LMX adapter: hash.lm2:140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-140)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5046a88d088390b0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5`](../../docs/core_catalog/bindings/hash.lm2#L334)

  MD5 in one step

  **Call shape [`apr_md5`](../../docs/core_catalog/bindings/hash.lm2#L334):**

  ```lm2
  hash\apr_util\md5(input_digest input_input input_inputLen)
  ```

  **C implementation:** [apr_md5.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-321)

  Source: [apr_md5.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-122) · [LMX adapter: hash.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-324) · [apr_md5.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-128) · [LMX adapter: hash.lm2:324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1ab1e4ac11333a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L120)

  Encode a password using an MD5 algorithm

  **Call shape [`apr_md5_encode`](../../docs/core_catalog/bindings/hash.lm2#L120):**

  ```lm2
  hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
  ```

  **C implementation:** [apr_md5.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-504)

  Source: [apr_md5.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-132) · [LMX adapter: hash.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-109) · [apr_md5.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-139) · [LMX adapter: hash.lm2:109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1675876de42f295f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L263)

  MD5 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

  **Call shape [`apr_md5_set_xlate`](../../docs/core_catalog/bindings/hash.lm2#L263):**

  ```lm2
  hash\apr_util\md5_set_xlate(input_context input_xlate)
  ```

  **C implementation:** [apr_md5.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-163)

  Source: [apr_md5.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-93) · [LMX adapter: hash.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-254) · [apr_md5.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-99) · [LMX adapter: hash.lm2:254](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-254)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_234d00a809100534).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\password_validate`](../../docs/core_catalog/bindings/hash.lm2#L104)

  Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it. On platforms that don't support crypt(3), this falls back to a clear text string comparison.

  **Call shape [`apr_password_validate`](../../docs/core_catalog/bindings/hash.lm2#L104):**

  ```lm2
  hash\apr_util\password_validate(input_passwd input_hash)
  ```

  **C implementation:** [apr_passwd.c:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-192)

  Source: [apr_md5.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-157) · [LMX adapter: hash.lm2:94](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-94) · [apr_md5.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-167) · [LMX adapter: hash.lm2:94](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-94)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_6a8a5d9888e0f0ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L135)

  Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.

  **Call shape [`apr_sha1_base64`](../../docs/core_catalog/bindings/hash.lm2#L135):**

  ```lm2
  hash\apr_util\sha1_base64(input_clear input_len input_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: SHA1 support is useful for migration purposes, but is less
  secure than Apache's password format, since Apache's (MD5)
  password format uses a random eight character salt to generate
  one of many possible hashes for the same password.  Netscape
  uses plain SHA1 without a salt, so the same password
  will always generate the same hash, making it easier
  to break since the search space is smaller.

  </details>

  **C implementation:** [apr_sha1.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-348)

  Source: [apr_sha1.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-67) · [LMX adapter: hash.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-125) · [apr_sha1.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-82) · [LMX adapter: hash.lm2:125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-125)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2aaf8354e842b63b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash`](../../docs/core_catalog/bindings/hash.lm2#L203)

  Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash`](../../docs/core_catalog/bindings/hash.lm2#L203):**

  ```lm2
  hash\apr_util\siphash(input_src input_len input_key input_c input_d)
  ```

  **C implementation:** [apr_siphash.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-98)

  Source: [apr_siphash.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-60) · [LMX adapter: hash.lm2:188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-188) · [apr_siphash.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-70) · [LMX adapter: hash.lm2:188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-188)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f68c5b92d62ea62e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24`](../../docs/core_catalog/bindings/hash.lm2#L173)

  Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash24`](../../docs/core_catalog/bindings/hash.lm2#L173):**

  ```lm2
  hash\apr_util\siphash24(input_src input_len input_key)
  ```

  **C implementation:** [apr_siphash.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-131)

  Source: [apr_siphash.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-92) · [LMX adapter: hash.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-161) · [apr_siphash.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-100) · [LMX adapter: hash.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8188a964af2c756b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L378)

  Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash24_auth`](../../docs/core_catalog/bindings/hash.lm2#L378):**

  ```lm2
  hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
  ```

  **C implementation:** [apr_siphash.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-152)

  Source: [apr_siphash.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-103) · [LMX adapter: hash.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-364) · [apr_siphash.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-114) · [LMX adapter: hash.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_f7bcfdebf05b8cca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48`](../../docs/core_catalog/bindings/hash.lm2#L183)

  Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash48`](../../docs/core_catalog/bindings/hash.lm2#L183):**

  ```lm2
  hash\apr_util\siphash48(input_src input_len input_key)
  ```

  **C implementation:** [apr_siphash.c:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-161)

  Source: [apr_siphash.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-118) · [LMX adapter: hash.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-161) · [apr_siphash.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-126) · [LMX adapter: hash.lm2:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5a5eeb223edae854).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L390)

  Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash48_auth`](../../docs/core_catalog/bindings/hash.lm2#L390):**

  ```lm2
  hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
  ```

  **C implementation:** [apr_siphash.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-188)

  Source: [apr_siphash.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-129) · [LMX adapter: hash.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-364) · [apr_siphash.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-140) · [LMX adapter: hash.lm2:364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-364)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_806be4195b2a6f08).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L412)

  Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

  **Result:** The hash value as a 64bit unsigned integer

  **Call shape [`apr_siphash_auth`](../../docs/core_catalog/bindings/hash.lm2#L412):**

  ```lm2
  hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
  ```

  **C implementation:** [apr_siphash.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-121)

  Source: [apr_siphash.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-74) · [LMX adapter: hash.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-395) · [apr_siphash.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-87) · [LMX adapter: hash.lm2:395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e9ac09439bcd11b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`hash\adler32`](../../docs/core_catalog/bindings/hash.lm2#L516)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_adler32`](../../docs/core_catalog/bindings/hash.lm2#L516):**

  ```lm2
  hash\gb\adler32(input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Hashing and Checksum Functions

  </details>

  **Implementation in header:** [gb.h:7052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7052) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  Source: [gb.h:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1750) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508) · [gb.h:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1756) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dc9af2074fe5918f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1756 (gb: gb_adler32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1756) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

- [`hash\crc32`](../../docs/core_catalog/bindings/hash.lm2#L522)

  **Call shape [`gb_crc32`](../../docs/core_catalog/bindings/hash.lm2#L522):**

  ```lm2
  hash\gb\crc32(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7220) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  Source: [gb.h:1758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1758) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_291ed1376352032b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1758 (gb: gb_crc32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1758) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

- [`hash\crc64`](../../docs/core_catalog/bindings/hash.lm2#L552)

  **Call shape [`gb_crc64`](../../docs/core_catalog/bindings/hash.lm2#L552):**

  ```lm2
  hash\gb\crc64(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7230) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  Source: [gb.h:1759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1759) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b4cb6090b5de4c12).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1759 (gb: gb_crc64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1759) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

- [`hash\fnv32`](../../docs/core_catalog/bindings/hash.lm2#L528)

  **Call shape [`gb_fnv32`](../../docs/core_catalog/bindings/hash.lm2#L528):**

  ```lm2
  hash\gb\fnv32(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7240) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  Source: [gb.h:1761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1761) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cd6818a6f3f6d087).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1761 (gb: gb_fnv32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1761) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

- [`hash\fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L534)

  **Call shape [`gb_fnv32a`](../../docs/core_catalog/bindings/hash.lm2#L534):**

  ```lm2
  hash\gb\fnv32a(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7264) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  Source: [gb.h:1763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1763) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_93e8ba0de736fdd8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1763 (gb: gb_fnv32a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1763) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

- [`hash\fnv64`](../../docs/core_catalog/bindings/hash.lm2#L558)

  **Call shape [`gb_fnv64`](../../docs/core_catalog/bindings/hash.lm2#L558):**

  ```lm2
  hash\gb\fnv64(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7252) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  Source: [gb.h:1762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1762) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_fe81db9404371a7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1762 (gb: gb_fnv64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1762) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

- [`hash\fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L564)

  **Call shape [`gb_fnv64a`](../../docs/core_catalog/bindings/hash.lm2#L564):**

  ```lm2
  hash\gb\fnv64a(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7276) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  Source: [gb.h:1764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1764) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d219db477de9dadc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1764 (gb: gb_fnv64a)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1764) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

- [`hash\murmur32`](../../docs/core_catalog/bindings/hash.lm2#L541)

  Default seed of 0x9747b28c NOTE(bill): I prefer using murmur64 for most hashes

  **Call shape [`gb_murmur32`](../../docs/core_catalog/bindings/hash.lm2#L541):**

  ```lm2
  hash\gb\murmur32(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7288) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  Source: [gb.h:1766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1766) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508) · [gb.h:1768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1768) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ea445baed02fcc86).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1768 (gb: gb_murmur32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1768) · [LMX adapter: hash.lm2:508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

- [`hash\murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L584)

  **Call shape [`gb_murmur32_seed`](../../docs/core_catalog/bindings/hash.lm2#L584):**

  ```lm2
  hash\gb\murmur32_seed(input_data input_len input_seed)
  ```

  **Implementation in header:** [gb.h:7291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7291) · [LMX adapter: hash.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)

  Source: [gb.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1771) · [LMX adapter: hash.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ffec062d3029a113).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1771 (gb: gb_murmur32_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1771) · [LMX adapter: hash.lm2:575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)

- [`hash\murmur64`](../../docs/core_catalog/bindings/hash.lm2#L570)

  **Call shape [`gb_murmur64`](../../docs/core_catalog/bindings/hash.lm2#L570):**

  ```lm2
  hash\gb\murmur64(input_data input_len)
  ```

  **Implementation in header:** [gb.h:7289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7289) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  Source: [gb.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1769) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_64d25dae16efa046).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1769 (gb: gb_murmur64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1769) · [LMX adapter: hash.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

- [`hash\murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L598)

  **Call shape [`gb_murmur64_seed`](../../docs/core_catalog/bindings/hash.lm2#L598):**

  ```lm2
  hash\gb\murmur64_seed(input_data input_len input_seed)
  ```

  **Implementation in header:** [gb.h:7338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7338) · [LMX adapter: hash.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)

  Source: [gb.h:1772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1772) · [LMX adapter: hash.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_02a24b418363c8e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1772 (gb: gb_murmur64_seed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1772) · [LMX adapter: hash.lm2:589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)

- [`hash\md4`](../../docs/core_catalog/bindings/hash.lm2#L306)

  MD4 digest computation

  **Call shape [`apr_md4`](../../docs/core_catalog/bindings/hash.lm2#L306):**

  ```lm2
  hash\apr_util\md4(input_digest input_input input_inputLen)
  ```

  **C implementation:** [apr_md4.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-280)

  Source: [apr_md4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-120) · [LMX adapter: hash.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-296) · [apr_md4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-126) · [LMX adapter: hash.lm2:296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2e62a922beaef536).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### XXH3: 64-bit and 128-bit results

Choose the output size and seed or secret variant, then use the matching interface.

| Arguments | Meaning and use |
| --- | --- |
| `data`, `input`, `len`, `length` | Input bytes and length for one-shot XXH3. |
| `state`, `statePtr`, `acc` | Prepared state for digest; `digest_long` writes working accumulators to `acc` without changing the input state. |
| `seed`, `seed64`, `secret`, `secretSize` | 64-bit seed, input secret and byte size. Public with-secret functions require at least `XXH3_SECRET_SIZE_MIN` bytes. |
| `secretBuffer`, `customSeed`, `customSeedSize`, `customSecret` | Output secret and source bytes used to derive it. `generateSecret` writes `secretSize` bytes; from-seed/init-custom-secret variants fill `XXH_SECRET_DEFAULT_SIZE` bytes. |
| `dst`, `h128` | `combine16` updates 16 bytes of `dst` by XOR with the two 64-bit halves of `h128` in little-endian representation. |
| `lane` | Index of the 64-bit accumulator updated by scalar-round/scramble; accumulators and input block have 8 lanes. |

- [`hash\XXH128`](../../docs/core_catalog/bindings/hash.lm2#L2028)

  Calculates the 128-bit hash of `data` using XXH3.

  **Result:** The calculated 128-bit XXH3 value.

  **Call shape [`XXH128`](../../docs/core_catalog/bindings/hash.lm2#L2028):**

  ```lm2
  hash\xxhash_modern\XXH128(input_data input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `data` and `data` + `len` must be valid,
  readable, contiguous memory. However, if `len` is `0`, `data` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:7328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7328) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

  Source: [xxhash.h:1815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1815) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017) · [xxhash.h:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1831) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7da40c924800d3bd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1831 (xxhash_modern: XXH128)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1831) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

- [`hash\XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1999)

  Calculates 128-bit unseeded variant of XXH3 of `data.`

  **Result:** The calculated 128-bit variant of XXH3 value.

  The 128-bit variant of XXH3 has more strength, but it has a bit of overhead
  for shorter inputs.

  This is equivalent to `XXH3_128bits_withSeed`() with a seed of `0`, however
  it may have slightly better performance due to constant propagation of the
  defaults.

  **Call shape [`XXH3_128bits`](../../docs/core_catalog/bindings/hash.lm2#L1999):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits(input_data input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): other seeding variants
  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:7292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7292) · [LMX adapter: hash.lm2:1988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1988)

  Source: [xxhash.h:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1380) · [LMX adapter: hash.lm2:1988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1988) · [xxhash.h:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1398) · [LMX adapter: hash.lm2:1988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1988)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_43c05cb1f434a727).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1398 (xxhash_modern: XXH3_128bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1398) · [LMX adapter: hash.lm2:1988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1988)

- [`hash\XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2840)

  Returns the calculated XXH3 128-bit hash value from an `XXH3_state_t`.

  **Result:** The calculated XXH3 128-bit hash value from that state.

  **Call shape [`XXH3_128bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2840):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  Calling XXH3_128bits_digest() will not affect `statePtr`, so you can update,
  digest, and update again.

  </details>

  **Implementation in header:** [xxhash.h:7377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7377) · [LMX adapter: hash.lm2:2833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2833)

  Source: [xxhash.h:1549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1549) · [LMX adapter: hash.lm2:2833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2833) · [xxhash.h:1564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1564) · [LMX adapter: hash.lm2:2833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2833)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9cd0c73b7a01d08f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1564 (xxhash_modern: XXH3_128bits_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1564) · [LMX adapter: hash.lm2:2833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2833)

- [`hash\XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2088)

  Calculates 128-bit variant of XXH3 with a custom "secret".

  **Result:** The calculated 128-bit variant of XXH3 value.

  It's possible to provide any blob of bytes as a "secret" to generate the hash. This makes it more difficult for an external actor to prepare an intentional collision. The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).

  However, the quality of the secret impacts the dispersion of the hash algorithm. Therefore, the secret _must_ look like a bunch of random bytes. Avoid "trivial" or structured data such as repeated sequences or a text document.

  Whenever in doubt about the "randomness" of the blob of bytes,
  consider employing `XXH3_generateSecret`() instead (see below). It will generate a proper high entropy secret derived from the blob of bytes. Another advantage of using XXH3_generateSecret() is that
  it guarantees that all bits within the initial blob of bytes
  will impact every bit of the output.

  This is not necessarily the case when using the blob of bytes directly
  because, when hashing _small_ inputs, only a portion of the secret is employed.

  **Call shape [`XXH3_128bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2088):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7301) · [LMX adapter: hash.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2066)

  Source: [xxhash.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1419) · [LMX adapter: hash.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2066) · [xxhash.h:1446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1446) · [LMX adapter: hash.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2066)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4795460fc2bc5511).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1446 (xxhash_modern: XXH3_128bits_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1446) · [LMX adapter: hash.lm2:2066](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2066)

- [`hash\XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2156)

  Calculates 128-bit seeded variant of XXH3 hash of `data.`

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  **Call shape [`XXH3_128bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2156):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: XXH3_64bits_withSecretandSeed(): contract is the same.

  </details>

  **Implementation in header:** [xxhash.h:7319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7319) · [LMX adapter: hash.lm2:2141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2141)

  Source: [xxhash.h:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1981) · [LMX adapter: hash.lm2:2141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2141) · [xxhash.h:1996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1996) · [LMX adapter: hash.lm2:2141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2141)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_25f409cf9aed049c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1996 (xxhash_modern: XXH3_128bits_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1996) · [LMX adapter: hash.lm2:2141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2141)

- [`hash\XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2037)

  Calculates 128-bit seeded variant of XXH3 hash of `data.`

  **Result:** The calculated 128-bit variant of XXH3 value.

  **Call shape [`XXH3_128bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2037):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note:
  seed == 0 produces the same results as `XXH3_64bits`().

  This variant generates a custom secret on the fly based on default secret
  altered using the `seed` value.

  While this operation is decently fast, note that it's not completely free.

  see: XXH3_128bits(), XXH3_128bits_withSecret(): other seeding variants
  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:7310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7310) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

  Source: [xxhash.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1399) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017) · [xxhash.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1418) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c6ef21c21ae38a99).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1418 (xxhash_modern: XXH3_128bits_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1418) · [LMX adapter: hash.lm2:2017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2017)

- [`hash\XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L2012)

  Calculates 64-bit unseeded variant of XXH3 hash of `input.`

  **Result:** The calculated 64-bit XXH3 hash value.

  **Call shape [`XXH3_64bits`](../../docs/core_catalog/bindings/hash.lm2#L2012):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits(input_input input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  note:
  This is equivalent to `XXH3_64bits_withSeed`() with a seed of `0`, however
  it may have slightly better performance due to constant propagation of the
  defaults.

  see:
  XXH3_64bits_withSeed(), XXH3_64bits_withSecret(): other seeding variants
  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6469) · [LMX adapter: hash.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2003)

  Source: [xxhash.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1127) · [LMX adapter: hash.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2003) · [xxhash.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1149) · [LMX adapter: hash.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2003)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ef396c0b182c0973).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1149 (xxhash_modern: XXH3_64bits)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1149) · [LMX adapter: hash.lm2:2003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2003)

- [`hash\XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2851)

  Returns the calculated XXH3 64-bit hash value from an `XXH3_state_t`.

  **Result:** The calculated XXH3 64-bit hash value from that state.

  **Call shape [`XXH3_64bits_digest`](../../docs/core_catalog/bindings/hash.lm2#L2851):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  Calling XXH3_64bits_digest() will not affect `statePtr`, so you can update,
  digest, and update again.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:6877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6877) · [LMX adapter: hash.lm2:2844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)

  Source: [xxhash.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1342) · [LMX adapter: hash.lm2:2844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844) · [xxhash.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1358) · [LMX adapter: hash.lm2:2844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_51e31110af40536b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1358 (xxhash_modern: XXH3_64bits_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1358) · [LMX adapter: hash.lm2:2844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)

- [`hash\XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2105)

  Calculates 64-bit variant of XXH3 with a custom "secret".

  **Result:** The calculated 64-bit XXH3 hash value.

  **Call shape [`XXH3_64bits_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L2105):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `data` and `data` + `len` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `data` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  It's possible to provide any blob of bytes as a "secret" to generate the hash. This makes it more difficult for an external actor to prepare an intentional collision. The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).

  However, the quality of the secret impacts the dispersion of the hash algorithm. Therefore, the secret _must_ look like a bunch of random bytes. Avoid "trivial" or structured data such as repeated sequences or a text document.

  Whenever in doubt about the "randomness" of the blob of bytes,
  consider employing `XXH3_generateSecret`() instead (see below). It will generate a proper high entropy secret derived from the blob of bytes. Another advantage of using XXH3_generateSecret() is that
  it guarantees that all bits within the initial blob of bytes
  will impact every bit of the output.

  This is not necessarily the case when using the blob of bytes directly
  because, when hashing _small_ inputs, only a portion of the secret is employed.

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:6476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6476) · [LMX adapter: hash.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2092)

  Source: [xxhash.h:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1186) · [LMX adapter: hash.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2092) · [xxhash.h:1218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1218) · [LMX adapter: hash.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2092)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_31b006cbd328e87a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1218 (xxhash_modern: XXH3_64bits_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1218) · [LMX adapter: hash.lm2:2092](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2092)

- [`hash\XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2137)

  Calculates 64/128-bit seeded variant of XXH3 hash of `data.`

  **Call shape [`XXH3_64bits_withSecretandSeed`](../../docs/core_catalog/bindings/hash.lm2#L2137):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
  ```

  **Implementation in header:** [xxhash.h:6489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6489) · [LMX adapter: hash.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2110)

  Source: [xxhash.h:1942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1942) · [LMX adapter: hash.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2110) · [xxhash.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1977) · [LMX adapter: hash.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2110)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_310372fd73f87f1f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1977 (xxhash_modern: XXH3_64bits_withSecretandSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1977) · [LMX adapter: hash.lm2:2110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2110)

- [`hash\XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2052)

  Calculates 64-bit seeded variant of XXH3 hash of `input.`

  **Result:** The calculated 64-bit XXH3 hash value.

  **Call shape [`XXH3_64bits_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L2052):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  note:
  seed == 0 produces the same results as `XXH3_64bits`().

  This variant generates a custom secret on the fly based on default secret
  altered using the `seed` value.

  While this operation is decently fast, note that it's not completely free.

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:6483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6483) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

  Source: [xxhash.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1151) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041) · [xxhash.h:1175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1175) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_01157d8d3937b2a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1175 (xxhash_modern: XXH3_64bits_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1175) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

- [`hash\XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2204)

  **Call shape [`XXH3_combine16`](../../docs/core_catalog/bindings/hash.lm2#L2204):**

  ```lm2
  hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
  ```

  **Implementation in header:** [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2198)

  Source: [xxhash.h:7451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2198)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_27070425e19cfa8f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7451 (xxhash_modern: XXH3_combine16)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2198)

- [`hash\XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1787)

  **Call shape [`XXH3_digest_long`](../../docs/core_catalog/bindings/hash.lm2#L1787):**

  ```lm2
  hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
  ```

  **Implementation in header:** [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1777)

  Source: [xxhash.h:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1777)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3a591be4f0b84629).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6840 (xxhash_modern: XXH3_digest_long)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1777)

- [`hash\XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2193)

  Derive a high-entropy secret from any user-defined content, named customSeed.

  **Result:** `XXH_OK` on success.
  `XXH_ERROR` on failure.

  The generated secret can be used in combination with `*_withSecret()` functions.
  The `_withSecret()` variants are useful to provide a higher level of protection
  than 64-bit seed, as it becomes much more difficult for an external actor to
  guess how to impact the calculation logic.

  The function accepts as input a custom seed of any length and any content,
  and derives from it a high-entropy secret of length `secretSize` into an
  already allocated buffer `secretBuffer.`

  The generated secret can then be used with any `*_withSecret()` variant.
  The functions `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

  **Upstream example:**

  ```c
     #include <stdio.h>
     #include <stdlib.h>
     #include <string.h>
     #define XXH_STATIC_LINKING_ONLY // expose unstable API
     #include "xxhash.h"
     // Hashes argv[2] using the entropy from argv[1].
     int main(int argc, char* argv[])
     {
         char secret[XXH3_SECRET_SIZE_MIN];
         if (argv != 3) { return 1; }
         XXH3_generateSecret(secret, sizeof(secret), argv[1], strlen(argv[1]));
         XXH64_hash_t h = XXH3_64bits_withSecret(
              argv[2], strlen(argv[2]),
              secret, sizeof(secret)
         );
         printf("%016llx\n", (unsigned long long) h);
     }
  ```

  **Call shape [`XXH3_generateSecret`](../../docs/core_catalog/bindings/hash.lm2#L2193):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
  ```

  <a id="worked-capi_8cc758caf46133f6"></a>
  **LMX example · `XXH3_generateSecret`**

  Collect the inputs of `XXH3_generateSecret` in one method description.

  ```lm2
  ReadXXH3GenerateSecret:
      @hash\xxhash_modern\XXH_NOESCAPE_void: secretBuffer
      size_t: secretSize
      @hash\xxhash_modern\XXH_NOESCAPE_const_void: customSeed
      size_t: customSeedSize
      return: hash\xxhash_modern\XXH_errorcode
      run:
          return: hash\xxhash_modern\XXH3_generateSecret(secretBuffer secretSize customSeed customSeedSize)
  ```

  Calling `run` yields a `XXH_errorcode` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  XXH3_128bits_reset_withSecret() and `XXH3_64bits_reset_withSecret`()
  are part of this list. They all accept a `secret` parameter
  which must be large enough for implementation reasons (>= `XXH3_SECRET_SIZE_MIN`)
  _and_ feature very high entropy (consist of random-looking bytes).
  These conditions can be a high bar to meet, so `XXH3_generateSecret`() can
  be employed to ensure proper quality.

  customSeed can be anything. It can have any size, even small ones,
  and its content can be anything, even "poor entropy" sources such as a bunch
  of zeroes. The resulting `secret` will nonetheless provide all required qualities.

  pre:
  - `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`
  - When `customSeedSize` > 0, supplying NULL as customSeed is undefined behavior.

  Example code:

  </details>

  **Implementation in header:** [xxhash.h:7459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7459) · [LMX adapter: hash.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2174)

  Source: [xxhash.h:1837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1837) · [LMX adapter: hash.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2174) · [xxhash.h:1895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1895) · [LMX adapter: hash.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2174)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_8cc758caf46133f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1895 (xxhash_modern: XXH3_generateSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1895) · [LMX adapter: hash.lm2:2174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2174)

- [`hash\XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2169)

  Generate the same secret as the _withSeed() variants.

  **Upstream example:**

  ```cpp
     #include <string>
     #define XXH_STATIC_LINKING_ONLY // expose unstable API
     #include "xxhash.h"
     // Slow, seeds each time
     class HashSlow {
         XXH64_hash_t seed;
     public:
         HashSlow(XXH64_hash_t s) : seed{s} {}
         size_t operator()(const std::string& x) const {
             return size_t{XXH3_64bits_withSeed(x.c_str(), x.length(), seed)};
         }
     };
     // Fast, caches the seeded secret for future uses.
     class HashFast {
         unsigned char secret[XXH3_SECRET_DEFAULT_SIZE];
     public:
         HashFast(XXH64_hash_t s) {
             XXH3_generateSecret_fromSeed(secret, seed);
         }
         size_t operator()(const std::string& x) const {
             return size_t{
                 XXH3_64bits_withSecret(x.c_str(), x.length(), secret, sizeof(secret))
             };
         }
     };
  ```

  **Call shape [`XXH3_generateSecret_fromSeed`](../../docs/core_catalog/bindings/hash.lm2#L2169):**

  ```lm2
  hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
  ```

  **Implementation in header:** [xxhash.h:7504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7504) · [LMX adapter: hash.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2161)

  Source: [xxhash.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1897) · [LMX adapter: hash.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2161) · [xxhash.h:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1935) · [LMX adapter: hash.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2161)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5022c866a9fdd82d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1935 (xxhash_modern: XXH3_generateSecret_fromSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1935) · [LMX adapter: hash.lm2:2161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2161)

- [`hash\XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2538)

  Scalar round for `XXH3_accumulate_512_scalar`().

  **Call shape [`XXH3_scalarRound`](../../docs/core_catalog/bindings/hash.lm2#L2538):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is extracted to its own function because the NEON path uses a combination
  of NEON and scalar.

  </details>

  **Implementation in header:** [xxhash.h:6050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6050) · [LMX adapter: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2526)

  Source: [xxhash.h:6042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6042) · [LMX adapter: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2526) · [xxhash.h:5359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5359) · [LMX adapter: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2526)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6448734258aaab42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5359 (xxhash_modern: XXH3_scalarRound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5359) · [LMX adapter: hash.lm2:2526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2526)

- [`hash\XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2521)

  **Call shape [`XXH3_scalarScrambleRound`](../../docs/core_catalog/bindings/hash.lm2#L2521):**

  ```lm2
  hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
  ```

  **Implementation in header:** [xxhash.h:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6099) · [LMX adapter: hash.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2511)

  Source: [xxhash.h:5363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5363) · [LMX adapter: hash.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2511)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_98ac6c434c155476).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5363 (xxhash_modern: XXH3_scalarScrambleRound)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5363) · [LMX adapter: hash.lm2:2511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2511)

- [`hash\XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2582)

  **Call shape [`XXH3_initCustomSecret_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2582):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
  ```

  **Implementation in header:** [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

  Source: [xxhash.h:5969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_77b97ff98d564099).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5969 (xxhash_modern: XXH3_initCustomSecret_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

- [`hash\XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2588)

  **Call shape [`XXH3_initCustomSecret_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2588):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
  ```

  **Implementation in header:** [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

  Source: [xxhash.h:6131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_44822593dd8f2a21).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6131 (xxhash_modern: XXH3_initCustomSecret_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2576)

### Block processing and computational variants

This family contains algorithm steps for different input lengths and instruction sets.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `input_1`, `input_2`, `len` | Input bytes and length. `mix16B` reads 16 bytes, `mix32B` reads 16 bytes from each input, and accumulate-512 processes a 64-byte stripe. |
| `acc` | Working accumulators: XXH3 accumulate/scramble updates 8 64-bit lanes; numeric `mult32to64_add64` takes a 64-bit value to add. |
| `secret`, `secretLen`, `secretSize`, `secretLimit`, `seed`, `seed64`, `customSecret` | Input secret, its byte length and last-stripe offset; seed is 64 bits. `initCustomSecret` writes `XXH_SECRET_DEFAULT_SIZE` bytes to `customSecret`. |
| `nbStripes`, `nbStripesPerBlock`, `nbStripesSoFarPtr` | Number of 64-byte stripes, stripes per block and mutable current-block stripe count. |
| `f_acc`, `f_scramble`, `f_initSec`, `f_hashLong`, `f_hl128` | Selected accumulation, scrambling, secret-initialization and long-input 64/128-bit hash functions. |
| `memPtr`, `ptr`, `align`, `dst`, `v64` | 32/64-bit word address and alignment mode; `writeLE64` stores `v64` into 8 bytes at `dst` in little-endian order. |
| `x`, `y`, `lhs`, `rhs` | Numeric operands for a 64-bit product of 32-bit values. |

- [`hash\XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1317)

  A bit slower than XXH3_mix16B, but handles multiply by zero better.

  **Call shape [`XXH128_mix32B`](../../docs/core_catalog/bindings/hash.lm2#L1317):**

  ```lm2
  hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1305)

  Source: [xxhash.h:7060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7060) · [LMX adapter: hash.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1305) · [xxhash.h:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1305)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_53d980204113a47b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7064 (xxhash_modern: XXH128_mix32B)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1305)

- [`hash\XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1609)

  **Call shape [`XXH3_128bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1609):**

  ```lm2
  hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
  ```

  **Implementation in header:** [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1593)

  Source: [xxhash.h:7268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1593)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_20769341237e24ab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7268 (xxhash_modern: XXH3_128bits_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1593)

- [`hash\XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1420)

  **Call shape [`XXH3_64bits_internal`](../../docs/core_catalog/bindings/hash.lm2#L1420):**

  ```lm2
  hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
  ```

  **Implementation in header:** [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1404)

  Source: [xxhash.h:6444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1404)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e9ee42fa35beceed).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6444 (xxhash_modern: XXH3_64bits_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1404)

- [`hash\XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2409)

  **Call shape [`XXH3_accumulate_512_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2409):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2399)

  Source: [xxhash.h:5142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2399)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_009908897a03fa16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5142 (xxhash_modern: XXH3_accumulate_512_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2399](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2399)

- [`hash\XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2423)

  **Call shape [`XXH3_accumulate_512_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2423):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2413)

  Source: [xxhash.h:5039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2413)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ff23e62f65cba257).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5039 (xxhash_modern: XXH3_accumulate_512_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2413)

- [`hash\XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2450)

  **Call shape [`XXH3_accumulate_512_lasx`](../../docs/core_catalog/bindings/hash.lm2#L2450):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_84074c1a3f10fcbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5822 (xxhash_modern: XXH3_accumulate_512_lasx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2459)

  **Call shape [`XXH3_accumulate_512_lsx`](../../docs/core_catalog/bindings/hash.lm2#L2459):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b3990102f9dfc80d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5758 (xxhash_modern: XXH3_accumulate_512_lsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2469)

  The bulk processing loop for NEON and WASM SIMD128.

  **Call shape [`XXH3_accumulate_512_neon`](../../docs/core_catalog/bindings/hash.lm2#L2469):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The NEON code path is actually partially scalar when running on AArch64. This
  is to optimize the pipelining and can have up to 15% speedup depending on the
  CPU, and it also mitigates some GCC codegen issues.

  see: XXH3_NEON_LANES for configuring this and details about this optimization.

  NEON's 32-bit to 64-bit long multiply takes a half vector of 32-bit
  integers instead of the other platforms which mask full 64-bit vectors,
  so the setup is more complicated than just shifting right.

  Additionally, there is an optimization for 4 lanes at once noted below.

  Since, as stated, the most optimal amount of lanes for Cortexes is 6,
  there needs to be *three* versions of the accumulate operation used
  for the remaining 2 lanes.

  WASM's SIMD128 uses SIMDe's arm_neon.h polyfill because the intrinsics overlap
  nearly perfectly.

  </details>

  **Implementation in header:** [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5366) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441) · [xxhash.h:5391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b90b02e689959003).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5391 (xxhash_modern: XXH3_accumulate_512_neon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2478)

  **Call shape [`XXH3_accumulate_512_rvv`](../../docs/core_catalog/bindings/hash.lm2#L2478):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_16f86657219c14ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5894 (xxhash_modern: XXH3_accumulate_512_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2488)

  Processes a 64 byte block of data using the scalar path.

  **Call shape [`XXH3_accumulate_512_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2488):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:6068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6068) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441) · [xxhash.h:6073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_69c5d7cbfa131357).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6073 (xxhash_modern: XXH3_accumulate_512_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2437)

  **Call shape [`XXH3_accumulate_512_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2437):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2427)

  Source: [xxhash.h:5248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2427)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ee446b46233021e8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5248 (xxhash_modern: XXH3_accumulate_512_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2427)

- [`hash\XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2497)

  **Call shape [`XXH3_accumulate_512_sve`](../../docs/core_catalog/bindings/hash.lm2#L2497):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_486603fd17bff0c3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5648 (xxhash_modern: XXH3_accumulate_512_sve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2506)

  **Call shape [`XXH3_accumulate_512_vsx`](../../docs/core_catalog/bindings/hash.lm2#L2506):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
  ```

  **Implementation in header:** [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  Source: [xxhash.h:5578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3316b566f7ea1fc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5578 (xxhash_modern: XXH3_accumulate_512_vsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2441)

- [`hash\XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2636)

  **Call shape [`XXH3_accumulate_sve`](../../docs/core_catalog/bindings/hash.lm2#L2636):**

  ```lm2
  hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
  ```

  **Implementation in header:** [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2625)

  Source: [xxhash.h:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2625)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fdb288837f209c2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5688 (xxhash_modern: XXH3_accumulate_sve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2625)

- [`hash\XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2687)

  Processes a large input for XXH3_update() and XXH3_digest_long().

  **Result:** Pointer past the end of `input` after processing

  **Call shape [`XXH3_consumeStripes`](../../docs/core_catalog/bindings/hash.lm2#L2687):**

  ```lm2
  hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike XXH3_hashLong_internal_loop(), this can process data that overlaps a block.

  </details>

  **Implementation in header:** [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2664)

  Source: [xxhash.h:6679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6679) · [LMX adapter: hash.lm2:2664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2664) · [xxhash.h:6697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2664)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e7984b148d43d0c5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6697 (xxhash_modern: XXH3_consumeStripes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2664)

- [`hash\XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1399)

  It's important for performance that XXH3_hashLong() is not inlined.

  **Call shape [`XXH3_hashLong_128b_default`](../../docs/core_catalog/bindings/hash.lm2#L1399):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Implementation in header:** [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1384)

  Source: [xxhash.h:7204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7204) · [LMX adapter: hash.lm2:1384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1384) · [xxhash.h:7208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1384)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_02d8281e49532d2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7208 (xxhash_modern: XXH3_hashLong_128b_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1384)

- [`hash\XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1525)

  **Call shape [`XXH3_hashLong_128b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1525):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Implementation in header:** [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1509)

  Source: [xxhash.h:7189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1509)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fcd11e7c70ed856a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7189 (xxhash_modern: XXH3_hashLong_128b_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1509)

- [`hash\XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1380)

  It's important for performance to pass `secretLen` (when it's static) to the compiler, so that it can properly optimize the vectorized loop.

  **Call shape [`XXH3_hashLong_128b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1380):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE
  breaks -Og, this is XXH_NO_INLINE.

  </details>

  **Implementation in header:** [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1364)

  Source: [xxhash.h:7217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7217) · [LMX adapter: hash.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1364) · [xxhash.h:7225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7f263453e6c959d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7225 (xxhash_modern: XXH3_hashLong_128b_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1364)

- [`hash\XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1629)

  It's important for performance that XXH3_hashLong is not inlined.

  **Call shape [`XXH3_hashLong_128b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1629):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Implementation in header:** [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1614)

  Source: [xxhash.h:7252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7252) · [LMX adapter: hash.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1614) · [xxhash.h:7256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1614)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_3fb5303517e81f0f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7256 (xxhash_modern: XXH3_hashLong_128b_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1614)

- [`hash\XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1359)

  **Call shape [`XXH3_hashLong_128b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1359):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
  ```

  **Implementation in header:** [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1344)

  Source: [xxhash.h:7235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1344)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4ea75fb72662fd0d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7235 (xxhash_modern: XXH3_hashLong_128b_withSeed_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1344](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1344)

- [`hash\XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1464)

  It's preferable for performance that XXH3_hashLong is not inlined, as it results in a smaller function for small data, easier to the instruction cache. Note that inside this no_inline function, we do inline the internal loop, and provide a statically defined secret size to allow optimization of vector loop.

  **Call shape [`XXH3_hashLong_64b_default`](../../docs/core_catalog/bindings/hash.lm2#L1464):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Implementation in header:** [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1447)

  Source: [xxhash.h:6382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6382) · [LMX adapter: hash.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1447) · [xxhash.h:6389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1447)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0846ae7fdf1b4dcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6389 (xxhash_modern: XXH3_hashLong_64b_default)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1447)

- [`hash\XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1504)

  **Call shape [`XXH3_hashLong_64b_internal`](../../docs/core_catalog/bindings/hash.lm2#L1504):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Implementation in header:** [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1488)

  Source: [xxhash.h:6352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1488)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_19518f19c39acde7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6352 (xxhash_modern: XXH3_hashLong_64b_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1488)

- [`hash\XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1443)

  It's important for performance to transmit secret's size (when it's static) so that the compiler can properly optimize the vectorized loop. This makes a big performance difference for "medium" keys (<1 KB) when using AVX instruction set. When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE breaks -Og, this is XXH_NO_INLINE.

  **Call shape [`XXH3_hashLong_64b_withSecret`](../../docs/core_catalog/bindings/hash.lm2#L1443):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
  ```

  **Implementation in header:** [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1425)

  Source: [xxhash.h:6367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6367) · [LMX adapter: hash.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1425) · [xxhash.h:6375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1425)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_76e4fd68840a20c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6375 (xxhash_modern: XXH3_hashLong_64b_withSecret)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1425)

- [`hash\XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1483)

  It's important for performance that XXH3_hashLong is not inlined.

  **Call shape [`XXH3_hashLong_64b_withSeed`](../../docs/core_catalog/bindings/hash.lm2#L1483):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
  ```

  **Implementation in header:** [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1468)

  Source: [xxhash.h:6427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6427) · [LMX adapter: hash.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1468) · [xxhash.h:6431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1468)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4dde472568b38433).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6431 (xxhash_modern: XXH3_hashLong_64b_withSeed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1468)

- [`hash\XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1588)

  Generate a custom key based on alteration of default XXH3_kSecret with the seed, and then use this key for long mode hashing.

  **Call shape [`XXH3_hashLong_64b_withSeed_internal`](../../docs/core_catalog/bindings/hash.lm2#L1588):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This operation is decently fast but nonetheless costs a little bit of time.
  Try to avoid it whenever possible (typically when seed==0).

  It's important for performance that XXH3_hashLong is not inlined. Not sure
  why (uop cache maybe?), but the difference is large and easily measurable.

  </details>

  **Implementation in header:** [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1571)

  Source: [xxhash.h:6396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6396) · [LMX adapter: hash.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1571) · [xxhash.h:6408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1571)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7f1d4dd4cfe24ed5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6408 (xxhash_modern: XXH3_hashLong_64b_withSeed_internal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1571)

- [`hash\XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2659)

  **Call shape [`XXH3_hashLong_internal_loop`](../../docs/core_catalog/bindings/hash.lm2#L2659):**

  ```lm2
  hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
  ```

  **Implementation in header:** [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)

  Source: [xxhash.h:6272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_524586ba69016a24).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6272 (xxhash_modern: XXH3_hashLong_internal_loop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)

- [`hash\XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2232)

  Assumption: `secret` size is >= XXH3_SECRET_SIZE_MIN

  **Call shape [`XXH3_len_0to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2232):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  Source: [xxhash.h:7041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7041) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220) · [xxhash.h:7045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_7dd0123d5a75a41e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7045 (xxhash_modern: XXH3_len_0to16_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

- [`hash\XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2274)

  **Call shape [`XXH3_len_0to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2274):**

  ```lm2
  hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  Source: [xxhash.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1bb641face33291c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4741 (xxhash_modern: XXH3_len_0to16_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

- [`hash\XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1679)

  **Call shape [`XXH3_len_129to240_128b`](../../docs/core_catalog/bindings/hash.lm2#L1679):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Implementation in header:** [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

  Source: [xxhash.h:7120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ee8fec7c4c35458e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7120 (xxhash_modern: XXH3_len_129to240_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

- [`hash\XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1707)

  **Call shape [`XXH3_len_129to240_64b`](../../docs/core_catalog/bindings/hash.lm2#L1707):**

  ```lm2
  hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Implementation in header:** [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

  Source: [xxhash.h:4876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_83f58f6ceabf9915).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4876 (xxhash_modern: XXH3_len_129to240_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

- [`hash\XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1689)

  **Call shape [`XXH3_len_17to128_128b`](../../docs/core_catalog/bindings/hash.lm2#L1689):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Implementation in header:** [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

  Source: [xxhash.h:7076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_14073a38494508fb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7076 (xxhash_modern: XXH3_len_17to128_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

- [`hash\XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1718)

  For mid range keys, XXH3 uses a Mum-hash variant.

  **Call shape [`XXH3_len_17to128_64b`](../../docs/core_catalog/bindings/hash.lm2#L1718):**

  ```lm2
  hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
  ```

  **Implementation in header:** [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

  Source: [xxhash.h:4838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4838) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693) · [xxhash.h:4840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_678646b6106d5e10).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4840 (xxhash_modern: XXH3_len_17to128_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1693)

- [`hash\XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2243)

  ========================================== XXH3 128 bits (a.k.a XXH128) ========================================== XXH3's 128-bit variant has better mixing and strength than the 64-bit variant, even without counting the significantly larger output size.

  **Call shape [`XXH3_len_1to3_128b`](../../docs/core_catalog/bindings/hash.lm2#L2243):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For example, extra steps are taken to mitigate the seed-dependent collisions
  in 17-240 byte inputs (See XXH3_mix16B and XXH128_mix32B). Note that these
  steps only mitigate, they do not eliminate the issue: see the DISCLAIMER
  above XXH3_mix16B() for the cases that get through.

  This strength naturally comes at the cost of some speed, especially on short
  lengths. Note that longer hashes are about as fast as the 64-bit version
  due to it using only a slight modification of the 64-bit loop.

  XXH128 is also more oriented towards 64-bit machines. It is still extremely
  fast for a _128-bit_ hash on 32-bit (it usually clears XXH64).

  </details>

  **Implementation in header:** [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  Source: [xxhash.h:6894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6894) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220) · [xxhash.h:6914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_88193e53ee1f0912).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6914 (xxhash_modern: XXH3_len_1to3_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

- [`hash\XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2283)

  At very short lengths, there isn't enough input to fully hide secrets, or use the entire secret.

  **Call shape [`XXH3_len_1to3_64b`](../../docs/core_catalog/bindings/hash.lm2#L2283):**

  ```lm2
  hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There is also only a limited amount of mixing we can do before significantly
  impacting performance.

  Therefore, we use different sections of the secret and always mix two secret
  samples with an XOR. This should have no effect on performance on the
  seedless or withSeed variants because everything _should_ be constant folded
  by modern compilers.

  The XOR mixing hides individual parts of the secret and increases entropy.

  This adds an extra layer of strength for custom secrets.

  </details>

  **Implementation in header:** [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  Source: [xxhash.h:4669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4669) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263) · [xxhash.h:4686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_cde1f4dee991ba72).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4686 (xxhash_modern: XXH3_len_1to3_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

- [`hash\XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2251)

  **Call shape [`XXH3_len_4to8_128b`](../../docs/core_catalog/bindings/hash.lm2#L2251):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  Source: [xxhash.h:6943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_437281d0da59dca0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6943 (xxhash_modern: XXH3_len_4to8_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

- [`hash\XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2291)

  **Call shape [`XXH3_len_4to8_64b`](../../docs/core_catalog/bindings/hash.lm2#L2291):**

  ```lm2
  hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  Source: [xxhash.h:4708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_561892d5a185d67b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4708 (xxhash_modern: XXH3_len_4to8_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

- [`hash\XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2259)

  **Call shape [`XXH3_len_9to16_128b`](../../docs/core_catalog/bindings/hash.lm2#L2259):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  Source: [xxhash.h:6970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_70ecacebdba8189f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6970 (xxhash_modern: XXH3_len_9to16_128b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2220](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2220)

- [`hash\XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2299)

  **Call shape [`XXH3_len_9to16_64b`](../../docs/core_catalog/bindings/hash.lm2#L2299):**

  ```lm2
  hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
  ```

  **Implementation in header:** [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  Source: [xxhash.h:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5c48a76a328d1805).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4724 (xxhash_modern: XXH3_len_9to16_64b)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2263)

- [`hash\XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1660)

  DISCLAIMER: the mid-size code path built on XXH3_mix16B() (lengths 17 to 240) has known collision weaknesses. XXH3 is a non-cryptographic hash: collision resistance is not one of its guarantees, and the seed (or custom secret) only makes intentional collisions *harder*, it is not a security boundary. These weaknesses are nonetheless documented here, so that users relying on a seed for a low per-pair collision probability know what to expect.

  **Call shape [`XXH3_mix16B`](../../docs/core_catalog/bindings/hash.lm2#L1660):**

  ```lm2
  hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1) XXH3_mul128_fold64() does not separate complemented multiplicands.
  Modulo 2^128, and with s = a + b + 1 :
  (~a) * (~b) == a*b + s - (s + 1) * 2^64
  so the low half of the product gains `s` while the high half loses `s`.
  Since carry chains are short, both halves happen to flip the same bits
  fairly often, leaving their xor (the "fold") unchanged with probability
  ~2^-27, instead of the ideal 2^-64. Complementing a single multiplicand
  behaves the same way.

  Consequence for XXH3_64bits(): for any length in [32, 240], two messages
  differing only by the complement of their first 8 (or first 16) bytes
  collide with probability ~2^-27 over a uniformly random secret. The
  _withSeed variant is also affected, but its collision probability depends
  on the chosen pair because the 64-bit seed produces a structured secret.
  A fixed pair has been measured to collide with probability ~2^-21 over
  random seeds. This is an observed result, not a known upper bound.

  Consequence for XXH128(): XXH128_mix32B() mixes each 16-byte chunk a
  second time as a raw 64-bit sum, which normally breaks the pattern above.
  But that sum is *also* invariant under complementation when
  w0 + w1 == 2^64 - 1, and under that additional constraint both output
  halves collide simultaneously, again with probability ~2^-27 over a
  uniformly random secret. The seeded variant is also affected, and its
  exact probability can similarly depend on the chosen pair.
  So the 128-bit variant is _not_ immune, contrarily to what was previously
  believed, and its effective margin here (2^-27 vs. an ideal 2^-128) is
  even thinner than the 64-bit one.

  Detailed analysis and measurements in
  https://github.com/Cyan4973/xxHash/issues/1127 .

  2) *seed-dependent* multicollisions, due to multiplication by zero: when one
  of the two multiplicands below is zero, the whole 16-byte chunk stops
  contributing to the hash, so all chunks sharing this property collide.
  For random inputs, this is a 1 in 2^63 chance of 8 consecutive bytes
  cancelling out, in a function invoked at most 16 times per hash, hence
  essentially unreachable by accident. But it is trivially reachable by an
  attacker who knows the secret (i.e. the unseeded variants). For
  comparison, classic UMAC takes a 1 in 2^31 chance of 4 consecutive bytes
  cancelling out the secret an arbitrary number of times (addressed for
  long inputs in XXH3_accumulate_512).

  None of the above can be fixed without changing XXH3_mix16B(), which would
  change every hash value in the [17, 240] range, and XXH3 output values are
  now frozen. Therefore, if adversarial collision resistance matters for your
  use case, use a cryptographic hash or a MAC instead.

  </details>

  **Implementation in header:** [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1647)

  Source: [xxhash.h:4751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4751) · [LMX adapter: hash.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1647) · [xxhash.h:4806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1647)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0c5cf4aec90544bc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4806 (xxhash_modern: XXH3_mix16B)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1647)

- [`hash\XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1642)

  **Call shape [`XXH3_mix2Accs`](../../docs/core_catalog/bindings/hash.lm2#L1642):**

  ```lm2
  hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
  ```

  **Implementation in header:** [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1634)

  Source: [xxhash.h:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1634)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_c77c83efa63e8677).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6305 (xxhash_modern: XXH3_mix2Accs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1634)

- [`hash\XXH3_scrambleAcc_avx2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1)

  **Call form `XXH3_scrambleAcc_avx2`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)

  Source: [xxhash.h:5177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_de4f1a92b1b8b1e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5177 (xxhash_modern: XXH3_scrambleAcc_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)

- [`hash\XXH3_scrambleAcc_avx512`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b)

  XXH3_scrambleAcc: Scrambles the accumulators to improve mixing.

  **Call form `XXH3_scrambleAcc_avx512`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  <details>
  <summary>Details from the library documentation</summary>

  Multiplication isn't perfect, as explained by Google in HighwayHash:

  // Multiplication mixes/scrambles bytes 0-7 of the 64-bit result to
  // varying degrees. In descending order of goodness, bytes
  // 3 4 2 5 1 6 0 7 have quality 228 224 164 160 100 96 36 32.
  // As expected, the upper and lower bytes are much worse.

  Source: https://github.com/google/highwayhash/blob/0aaf66b/highwayhash/hh_avx2.h#L291

  Since our algorithm uses a pseudorandom secret to add some variance into the
  mix, we don't need to (or want to) mix as often or as much as HighwayHash does.

  This isn't as tight as XXH3_accumulate, but still written in SIMD to avoid
  extraction.

  Both XXH3_64bits and XXH3_128bits use this subroutine.

  </details>

  **Implementation in header:** [xxhash.h:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)

  Source: [xxhash.h:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5067) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211) · [xxhash.h:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b727f5634931d72b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5089 (xxhash_modern: XXH3_scrambleAcc_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)

- [`hash\XXH3_scrambleAcc_lasx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5)

  **Call form `XXH3_scrambleAcc_lasx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)

  Source: [xxhash.h:5856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e30849b89f0144a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5856 (xxhash_modern: XXH3_scrambleAcc_lasx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)

- [`hash\XXH3_scrambleAcc_lsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b)

  **Call form `XXH3_scrambleAcc_lsx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)

  Source: [xxhash.h:5792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1680c2be9980631b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5792 (xxhash_modern: XXH3_scrambleAcc_lsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)

- [`hash\XXH3_scrambleAcc_neon`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929)

  **Call form `XXH3_scrambleAcc_neon`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)

  Source: [xxhash.h:5519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b880b90303149929).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5519 (xxhash_modern: XXH3_scrambleAcc_neon)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)

- [`hash\XXH3_scrambleAcc_rvv`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63)

  **Call form `XXH3_scrambleAcc_rvv`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)

  Source: [xxhash.h:5939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_97f4f147cc069c63).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5939 (xxhash_modern: XXH3_scrambleAcc_rvv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)

- [`hash\XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2394)

  Scrambles the accumulators after a large chunk has been read

  **Call shape [`XXH3_scrambleAcc_scalar`](../../docs/core_catalog/bindings/hash.lm2#L2394):**

  ```lm2
  hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
  ```

  **Implementation in header:** [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2385)

  Source: [xxhash.h:6117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6117) · [LMX adapter: hash.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2385) · [xxhash.h:6122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2385)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_31f0167e709bb7ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6122 (xxhash_modern: XXH3_scrambleAcc_scalar)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2385)

- [`hash\XXH3_scrambleAcc_sse2`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e)

  **Call form `XXH3_scrambleAcc_sse2`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)

  Source: [xxhash.h:5284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d523b2b61a48315e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5284 (xxhash_modern: XXH3_scrambleAcc_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)

- [`hash\XXH3_scrambleAcc_vsx`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727)

  **Call form `XXH3_scrambleAcc_vsx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **Implementation in header:** [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)

  Source: [xxhash.h:5614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6cebb4ceafdbe727).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5614 (xxhash_modern: XXH3_scrambleAcc_vsx)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)

- [`hash\XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3086)

  Calculates a 32-bit to 64-bit long multiply.

  **Result:** 64-bit product of the low 32 bits of `x` and `y.`

  **Call shape [`XXH_mult32to64`](../../docs/core_catalog/bindings/hash.lm2#L3086):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64(input_x input_y)
  ```

  <a id="worked-capi_fc3a42549028395c"></a>
  **LMX example · `XXH_mult32to64`**

  Collect the inputs of `XXH_mult32to64` in one method description.

  ```lm2
  ReadXXHMult32to64:
      hash\xxhash_modern\xxh_u64: x
      hash\xxhash_modern\xxh_u64: y
      return: hash\xxhash_modern\xxh_u64
      run:
          return: hash\xxhash_modern\XXH_mult32to64(x y)
  ```

  Calling `run` yields a `xxh_u64` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Implemented as a macro.

  Wraps `__emulu` on MSVC x86 because it tends to call `__allmul` when it doesn't
  need to (but it shouldn't need to anyways, it is about 7 instructions to do
  a 64x64 multiply...). Since we know that this will _always_ emit `MULL`, we
  use that instead of the normal method.

  If you are compiling for platforms like Thumb-1 and don't have a better option,
  you may also want to write your own long multiply routine here.

  </details>

  **Implementation in header:** [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3078)

  Source: [xxhash.h:4433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4433) · [LMX adapter: hash.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3078) · [xxhash.h:4450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3078)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fc3a42549028395c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4450 (xxhash_modern: XXH_mult32to64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:3078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3078)

- [`hash\XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3074)

  In XXH3_scalarRound(), GCC and Clang have a similar codegen issue, where they emit an excess mask and a full 64-bit multiply-add (MADD X-form).

  **Call shape [`XXH_mult32to64_add64`](../../docs/core_catalog/bindings/hash.lm2#L3074):**

  ```lm2
  hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  While this might not seem like much, as AArch64 is a 64-bit architecture, only
  big Cortex designs have a full 64-bit multiplier.

  On the little cores, the smaller 32-bit multiplier is used, and full 64-bit
  multiplies expand to 2-3 multiplies in microcode. This has a major penalty
  of up to 4 latency cycles and 2 stall cycles in the multiply pipeline.

  Thankfully, AArch64 still provides the 32-bit long multiply-add (UMADDL) which does
  not have this penalty and does the mask automatically.

  </details>

  **Implementation in header — source variants:** [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:3065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3065) · [xxhash.h:6036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6036) · [LMX adapter: hash.lm2:3065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3065)

  Source: [xxhash.h:6012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6012) · [LMX adapter: hash.lm2:3065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3065) · [xxhash.h:6027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:3065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3065)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_afa73e02fa14ab14).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6027 (xxhash_modern: XXH_mult32to64_add64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:3065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-3065)

- [`hash\XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1223)

  **Call shape [`XXH_readBE32`](../../docs/core_catalog/bindings/hash.lm2#L1223):**

  ```lm2
  hash\xxhash_modern\XXH_readBE32(input_memPtr)
  ```

  **Implementation in header — source variants:** [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218) · [xxhash.h:2886](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2886) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

  Source: [xxhash.h:2871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_07fa92b2f3cf2af4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2871 (xxhash_modern: XXH_readBE32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

- [`hash\XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1238)

  **Call shape [`XXH_readBE64`](../../docs/core_catalog/bindings/hash.lm2#L1238):**

  ```lm2
  hash\xxhash_modern\XXH_readBE64(input_memPtr)
  ```

  **Implementation in header — source variants:** [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233) · [xxhash.h:3455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3455) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

  Source: [xxhash.h:3436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2f5aee7c7a1cd1de).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3436 (xxhash_modern: XXH_readBE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

- [`hash\XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1229)

  XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

  **Call shape [`XXH_readLE32`](../../docs/core_catalog/bindings/hash.lm2#L1229):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32(input_memPtr)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is ideal for older compilers which don't inline memcpy.

  </details>

  **Implementation in header — source variants:** [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218) · [xxhash.h:2881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2881) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

  Source: [xxhash.h:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2855) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218) · [xxhash.h:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5e1ac1ea1e2590ef).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2862 (xxhash_modern: XXH_readLE32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1218)

- [`hash\XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1538)

  **Call shape [`XXH_readLE32_align`](../../docs/core_catalog/bindings/hash.lm2#L1538):**

  ```lm2
  hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
  ```

  **Implementation in header:** [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1530)

  Source: [xxhash.h:2893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1530)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_804afe076de25b07).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2893 (xxhash_modern: XXH_readLE32_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1530)

- [`hash\XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1244)

  XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

  **Call shape [`XXH_readLE64`](../../docs/core_catalog/bindings/hash.lm2#L1244):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64(input_memPtr)
  ```

  **Implementation in header — source variants:** [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233) · [xxhash.h:3450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3450) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

  Source: [xxhash.h:3420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3420) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233) · [xxhash.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_fe72815877933aa8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3423 (xxhash_modern: XXH_readLE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1233)

- [`hash\XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1550)

  **Call shape [`XXH_readLE64_align`](../../docs/core_catalog/bindings/hash.lm2#L1550):**

  ```lm2
  hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
  ```

  **Implementation in header:** [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1542)

  Source: [xxhash.h:3462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1542)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2f93d7b29162ead5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3462 (xxhash_modern: XXH_readLE64_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1542)

- [`hash\XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2215)

  **Call shape [`XXH_writeLE64`](../../docs/core_catalog/bindings/hash.lm2#L2215):**

  ```lm2
  hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
  ```

  **Implementation in header:** [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2209)

  Source: [xxhash.h:4987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2209)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ae623d17919ef79c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4987 (xxhash_modern: XXH_writeLE64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2209)

- [`hash\XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2550)

  **Call shape [`XXH3_initCustomSecret_avx2`](../../docs/core_catalog/bindings/hash.lm2#L2550):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
  ```

  **Implementation in header:** [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2543)

  Source: [xxhash.h:5205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2543)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_2c812dbc84f99651).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5205 (xxhash_modern: XXH3_initCustomSecret_avx2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2543)

- [`hash\XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2561)

  **Call shape [`XXH3_initCustomSecret_avx512`](../../docs/core_catalog/bindings/hash.lm2#L2561):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
  ```

  **Implementation in header:** [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2554)

  Source: [xxhash.h:5112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2554)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1033cd4bc5d1d922).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5112 (xxhash_modern: XXH3_initCustomSecret_avx512)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2554)

- [`hash\XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2572)

  **Call shape [`XXH3_initCustomSecret_sse2`](../../docs/core_catalog/bindings/hash.lm2#L2572):**

  ```lm2
  hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
  ```

  **Implementation in header:** [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2565)

  Source: [xxhash.h:5312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2565)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_ff8234e5a59128ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5312 (xxhash_modern: XXH3_initCustomSecret_sse2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2565)

### XXH32

This is the 32-bit xxHash variant with one-shot and streaming interfaces.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 32-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 32-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1566)

  Calculates the 32-bit hash of `input` using xxHash32.

  **Result:** The calculated 32-bit xxHash32 value.

  **Call shape [`XXH32`](../../docs/core_catalog/bindings/hash.lm2#L1566):**

  ```lm2
  hash\xxhash_modern\XXH32(input_input input_length input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:3207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3207) · [LMX adapter: hash.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1555)

  Source: [xxhash.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-628) · [LMX adapter: hash.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1555) · [xxhash.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-644) · [LMX adapter: hash.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1555)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_327485432ae5d732).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:644 (xxhash_modern: XXH32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-644) · [LMX adapter: hash.lm2:1555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1555)

  <a id="scenario-xxhash-binary-length"></a>
  **Hash bytes beyond an embedded zero**

  Use the four bytes a, b, zero and c. Pass an explicit length to XXH32 so the zero does not truncate the message as a string terminator.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashBinaryLength:
      return: int
      run:
          []char: known := "abc"
          []uchar: bytes := [97 98 0 99]
          hash\xxhash_modern\XXH32_hash_t:
              whole := hash\XXH32(@bytes[0] 4 0)
              prefix := hash\XXH32(@bytes[0] 2 0)
          if: whole = prefix || hash\XXH32(@known[0] 3 0) != 0x32d153ff
              return: 1
          if: hash\XXH32(@bytes[0] 4 42) = whole
              return: 1
          Standard\puts("xxhash-binary-length: ok")
          return: 0
  ```

  The four-byte hash differs from the two-byte prefix hash. The known “abc” vector also gives 0x32D153FF with seed zero.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.lm3&lang=en&ref=main#line-1)

- [`hash\XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2607)

  Consumes a block of data for XXH32().

  **Result:** the end input pointer.

  **Call shape [`XXH32_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2607):**

  ```lm2
  hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
  ```

  **Implementation in header:** [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2593)

  Source: [xxhash.h:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3030) · [LMX adapter: hash.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2593) · [xxhash.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2593)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_5218d1d4ff9231ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3037 (xxhash_modern: XXH32_consumeLong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2593)

- [`hash\XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2912)

  Returns the calculated hash value from an `XXH32_state_t`.

  **Result:** The calculated 32-bit xxHash32 value from that state.

  **Call shape [`XXH32_digest`](../../docs/core_catalog/bindings/hash.lm2#L2912):**

  ```lm2
  hash\xxhash_modern\XXH32_digest(input_statePtr)
  ```

  <a id="worked-capi_b75898e006e14d91"></a>
  **LMX example · `XXH32_digest`**

  Collect the inputs of `XXH32_digest` in one method description.

  ```lm2
  ReadXXH32Digest:
      const: @hash\xxhash_modern\XXH32_state_t: statePtr
      return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
      run:
          return: hash\xxhash_modern\XXH32_digest(statePtr)
  ```

  Calling `run` yields a `XXH_PUREF_XXH32_hash_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  Calling XXH32_digest() will not affect `statePtr`, so you can update,
  digest, and update again.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3305) · [LMX adapter: hash.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2905)

  Source: [xxhash.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-731) · [LMX adapter: hash.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2905) · [xxhash.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-747) · [LMX adapter: hash.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2905)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b75898e006e14d91).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:747 (xxhash_modern: XXH32_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-747) · [LMX adapter: hash.lm2:2905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2905)

- [`hash\XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2316)

  **Call shape [`XXH32_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2316):**

  ```lm2
  hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
  ```

  **Implementation in header:** [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2304)

  Source: [xxhash.h:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2304)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_4857118e968f6b43).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3181 (xxhash_modern: XXH32_endian_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2304)

- [`hash\XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2923)

  Merges the accumulator lanes together for XXH32()

  **Call shape [`XXH32_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2923):**

  ```lm2
  hash\xxhash_modern\XXH32_mergeAccs(input_acc)
  ```

  **Implementation in header:** [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2917)

  Source: [xxhash.h:3059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3059) · [LMX adapter: hash.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2917) · [xxhash.h:3064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2917)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_e6443bdf92ae6edc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3064 (xxhash_modern: XXH32_mergeAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2917](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2917)

<a id="example-capi_327485432ae5d732"></a>
#### LMX example · `XXH32`

Compute a 32-bit hash of the three ASCII bytes `abc` with seed 0.

```lm2
TextHash:
    const: @: bytes
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        size_t: length := 3
        hash\xxhash_modern\XXH32_hash_t: seed := 0
        return: hash\xxhash_modern\XXH32(bytes length seed)
```

The result is 852579327. Reproducing the value requires the same bytes, length and seed.

[`XXH32`](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_327485432ae5d732) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L65) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_xxhash_modern.help.lm2#L81)

**Practical examples**

- [Hash bytes beyond an embedded zero](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#scenario-xxhash-binary-length)
- [Serialize a 128-bit hash portably](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#scenario-xxhash-canonical-128)
- [Read an intermediate hash and continue the stream](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#scenario-xxhash-stream-snapshot)

### XXH64

This is the 64-bit xxHash variant; the seed and byte sequence determine the result.

| Arguments | Meaning and use |
| --- | --- |
| `input`, `length`, `len` | Input bytes and range length. |
| `seed` | Initial 64-bit hash seed. |
| `statePtr` | Prepared streaming state from which digest obtains the hash. |
| `acc`, `align` | Four 64-bit accumulators and input-alignment mode. `consumeLong` updates the accumulators; `mergeAccs` combines them. |

- [`hash\XXH64`](../../docs/core_catalog/bindings/hash.lm2#L2061)

  Calculates the 64-bit hash of `input` using xxHash64.

  **Result:** The calculated 64-bit xxHash64 value.

  **Call shape [`XXH64`](../../docs/core_catalog/bindings/hash.lm2#L2061):**

  ```lm2
  hash\xxhash_modern\XXH64(input_input input_length input_seed)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  pre:
  The memory between `input` and `input` + `length` must be valid,
  readable, contiguous memory. However, if `length` is `0`, `input` may be
  `NULL`. In C++, this also must be *TriviallyCopyable*.

  see: `single_shot_example` "Single Shot Example" for an example.

  </details>

  **Implementation in header:** [xxhash.h:3705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3705) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

  Source: [xxhash.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-893) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041) · [xxhash.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-909) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_9414e22b0fb42608).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:909 (xxhash_modern: XXH64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-909) · [LMX adapter: hash.lm2:2041](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2041)

- [`hash\XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2706)

  Consumes a block of data for XXH64().

  **Result:** the end input pointer.

  **Call shape [`XXH64_consumeLong`](../../docs/core_catalog/bindings/hash.lm2#L2706):**

  ```lm2
  hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
  ```

  **Implementation in header:** [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2692)

  Source: [xxhash.h:3557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3557) · [LMX adapter: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2692) · [xxhash.h:3564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2692)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_6eb37a2d22285302).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3564 (xxhash_modern: XXH64_consumeLong)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2692)

- [`hash\XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2875)

  Returns the calculated hash value from an `XXH64_state_t`.

  **Result:** The calculated 64-bit xxHash64 value from that state.

  **Call shape [`XXH64_digest`](../../docs/core_catalog/bindings/hash.lm2#L2875):**

  ```lm2
  hash\xxhash_modern\XXH64_digest(input_statePtr)
  ```

  <a id="worked-capi_0dc543cb77af2d6b"></a>
  **LMX example · `XXH64_digest`**

  Collect the inputs of `XXH64_digest` in one method description.

  ```lm2
  ReadXXH64Digest:
      @hash\xxhash_modern\XXH_NOESCAPE_const_XXH64_state_t: statePtr
      return: hash\xxhash_modern\XXH_PUREF_XXH64_hash_t
      run:
          return: hash\xxhash_modern\XXH64_digest(statePtr)
  ```

  Calling `run` yields a `XXH_PUREF_XXH64_hash_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  statePtr must not be `NULL`.

  pre:
  note:
  Calling XXH64_digest() will not affect `statePtr`, so you can update,
  digest, and update again.

  see: `streaming_example` "Streaming Example"

  </details>

  **Implementation in header:** [xxhash.h:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3800) · [LMX adapter: hash.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2868)

  Source: [xxhash.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-997) · [LMX adapter: hash.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2868) · [xxhash.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1013) · [LMX adapter: hash.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2868)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_0dc543cb77af2d6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1013 (xxhash_modern: XXH64_digest)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1013) · [LMX adapter: hash.lm2:2868](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2868)

  <a id="scenario-xxhash-stream-snapshot"></a>
  **Read an intermediate hash and continue the stream**

  Feed “first-” into XXH64, read an intermediate digest, then append “second”. Create the state once and use seed 42.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"

  XxhashStreamSnapshot:
      return: int
      run:
          []char:
              first := "first-"
              second := "second"
              whole := "first-second"
          @hash\xxhash_modern\XXH64_state_t: state := hash\XXH64_createState()
          if: state = 0
              return: 1
          int: failed := hash\XXH64_reset(state 42) != 0
          if: failed = 0
              failed := hash\XXH64_update(state @first[0] 6) != 0
          if: failed = 0
              failed := hash\XXH64_digest(state) != hash\XXH64(@first[0] 6 42)
          if: failed = 0
              failed := hash\XXH64_update(state @second[0] 6) != 0
          if: failed = 0
              failed := hash\XXH64_digest(state) != hash\XXH64(@whole[0] 12 42)
          if: hash\XXH64_freeState(state) != 0 || failed != 0
              return: 1
          Standard\puts("xxhash-stream-snapshot: ok")
          return: 0
  ```

  The intermediate digest matches the prefix; the final digest matches the entire message. Reading a digest does not reset accumulated state.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.lm3&lang=en&ref=main#line-1)

- [`hash\XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2334)

  The implementation for `XXH64`().

  **Result:** The calculated hash.

  **Call shape [`XXH64_endian_align`](../../docs/core_catalog/bindings/hash.lm2#L2334):**

  ```lm2
  hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
  ```

  **Implementation in header:** [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2321)

  Source: [xxhash.h:3673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3673) · [LMX adapter: hash.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2321) · [xxhash.h:3682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2321)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_d215c06bd00a4190).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3682 (xxhash_modern: XXH64_endian_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2321)

- [`hash\XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2934)

  Merges the accumulator lanes together for XXH64()

  **Call shape [`XXH64_mergeAccs`](../../docs/core_catalog/bindings/hash.lm2#L2934):**

  ```lm2
  hash\xxhash_modern\XXH64_mergeAccs(input_acc)
  ```

  **Implementation in header:** [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2928)

  Source: [xxhash.h:3595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3595) · [LMX adapter: hash.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2928) · [xxhash.h:3600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2928)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b2d79ba51ae27877).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3600 (xxhash_modern: XXH64_mergeAccs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2928)

<a id="purpose-representation"></a>
## Representation and comparison

An existing hash is converted to a stable byte representation or compared with another result in the same format.

| Arguments | Meaning and use |
| --- | --- |
| `hash`, `dst`, `src` | Numeric hash and canonical big-endian representation of 4/8/16 bytes for XXH32/64/128. `canonicalFromHash` writes `dst`; `hashFromCanonical` reads `src`. |
| `h128_1`, `h128_2`, `h1`, `h2` | Two 128-bit hashes: `cmp` takes addresses and returns their ordering; `isEqual` takes values and tests equality. |

- [`hash\XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1799)

  Converts an `XXH128_hash_t` to a big endian `XXH128_canonical_t`.

  **Call shape [`XXH128_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1799):**

  ```lm2
  hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:7422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7422) · [LMX adapter: hash.lm2:1792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1792)

  Source: [xxhash.h:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1601) · [LMX adapter: hash.lm2:1792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1792) · [xxhash.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1611) · [LMX adapter: hash.lm2:1792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1792)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_a977de4c77947022).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1611 (xxhash_modern: XXH128_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1611) · [LMX adapter: hash.lm2:1792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1792)

  <a id="scenario-xxhash-canonical-128"></a>
  **Serialize a 128-bit hash portably**

  Hash asset/texture.png with XXH3 and convert the 128-bit result into 16 canonical bytes.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/hash.lm2"
  include: "../bindings/extensions/xxhash_modern.lm2"

  XxhashCanonical128:
      return: int
      run:
          []char: name := "asset/texture.png"
          hash\xxhash_modern\XXH128_hash_t: value := hash\XXH3_128bits(@name[0] 17)
          XxhashNative\Canonical128: bytes
          hash\XXH128_canonicalFromHash(@bytes value)
          hash\xxhash_modern\XXH128_hash_t: restored := hash\XXH128_hashFromCanonical(@bytes)
          if: restored\low64 != value\low64 || restored\high64 != value\high64
              return: 1
          if: bytes\digest[0] != ((value\high64 >> 56) & 255)
              return: 1
          if: bytes\digest[15] != (value\low64 & 255)
              return: 1
          Standard\puts("xxhash-canonical-128: ok")
          return: 0
  ```

  Decoding restores both 64-bit halves. The first byte is the most significant byte of the high half, making the saved representation independent of CPU byte order.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.lm3&lang=en&ref=main#line-1)

- [`hash\XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2888)

  Compares two `XXH128_hash_t`

  **Result:** >0 if `h128_1`  > `h128_2`
  =0 if `h128_1` == `h128_2`
  <0 if `h128_1`  < `h128_2`

  **Call shape [`XXH128_cmp`](../../docs/core_catalog/bindings/hash.lm2#L2888):**

  ```lm2
  hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This comparator is compatible with stdlib's `qsort()`/`bsearch()`.

  </details>

  **Implementation in header:** [xxhash.h:7408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7408) · [LMX adapter: hash.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2880)

  Source: [xxhash.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1582) · [LMX adapter: hash.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2880) · [xxhash.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1594) · [LMX adapter: hash.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2880)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_82050e4386a73973).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1594 (xxhash_modern: XXH128_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1594) · [LMX adapter: hash.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2880)

- [`hash\XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2828)

  Converts an `XXH128_canonical_t` to a native `XXH128_hash_t`.

  **Result:** The converted hash.

  **Call shape [`XXH128_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2828):**

  ```lm2
  hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  src must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:7435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7435) · [LMX adapter: hash.lm2:2821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2821)

  Source: [xxhash.h:1613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1613) · [LMX adapter: hash.lm2:2821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2821) · [xxhash.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1624) · [LMX adapter: hash.lm2:2821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2821)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f83924b708b24616).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1624 (xxhash_modern: XXH128_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1624) · [LMX adapter: hash.lm2:2821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2821)

- [`hash\XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L745)

  Check equality of two XXH128_hash_t values

  **Result:** `1` if `h1` and `h2` are equal.
  `0` if they are not.

  **Call shape [`XXH128_isEqual`](../../docs/core_catalog/bindings/hash.lm2#L745):**

  ```lm2
  hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
  ```

  **Implementation in header:** [xxhash.h:7397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7397) · [LMX adapter: hash.lm2:737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-737)

  Source: [xxhash.h:1571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1571) · [LMX adapter: hash.lm2:737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-737) · [xxhash.h:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1580) · [LMX adapter: hash.lm2:737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-737)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_b00a50d9054b3b6e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1580 (xxhash_modern: XXH128_isEqual)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1580) · [LMX adapter: hash.lm2:737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-737)

- [`hash\XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1730)

  Converts an `XXH32_hash_t` to a big endian `XXH32_canonical_t`.

  **Call shape [`XXH32_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1730):**

  ```lm2
  hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:3324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3324) · [LMX adapter: hash.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

  Source: [xxhash.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-759) · [LMX adapter: hash.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723) · [xxhash.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-770) · [LMX adapter: hash.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_f930caf481ee0e13).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:770 (xxhash_modern: XXH32_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-770) · [LMX adapter: hash.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

- [`hash\XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2900)

  Converts an `XXH32_canonical_t` to a native `XXH32_hash_t`.

  **Result:** The converted hash.

  **Call shape [`XXH32_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2900):**

  ```lm2
  hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
  ```

  <a id="worked-capi_1a816a8a97e669ae"></a>
  **LMX example · `XXH32_hashFromCanonical`**

  Collect the inputs of `XXH32_hashFromCanonical` in one method description.

  ```lm2
  ReadXXH32HashFromCanonical:
      const: @hash\xxhash_modern\XXH32_canonical_t: src
      return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
      run:
          return: hash\xxhash_modern\XXH32_hashFromCanonical(src)
  ```

  Calling `run` yields a `XXH_PUREF_XXH32_hash_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  src must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:3331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3331) · [LMX adapter: hash.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2893)

  Source: [xxhash.h:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-772) · [LMX adapter: hash.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2893) · [xxhash.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-784) · [LMX adapter: hash.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2893)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_1a816a8a97e669ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:784 (xxhash_modern: XXH32_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-784) · [LMX adapter: hash.lm2:2893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2893)

- [`hash\XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1941)

  Converts an `XXH64_hash_t` to a big endian `XXH64_canonical_t`.

  **Call shape [`XXH64_canonicalFromHash`](../../docs/core_catalog/bindings/hash.lm2#L1941):**

  ```lm2
  hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  dst must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3819) · [LMX adapter: hash.lm2:1934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1934)

  Source: [xxhash.h:1022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1022) · [LMX adapter: hash.lm2:1934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1934) · [xxhash.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1033) · [LMX adapter: hash.lm2:1934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1934)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_500862020779b3c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1033 (xxhash_modern: XXH64_canonicalFromHash)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1033) · [LMX adapter: hash.lm2:1934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1934)

- [`hash\XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2863)

  Converts an `XXH64_canonical_t` to a native `XXH64_hash_t`.

  **Result:** The converted hash.

  **Call shape [`XXH64_hashFromCanonical`](../../docs/core_catalog/bindings/hash.lm2#L2863):**

  ```lm2
  hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  src must not be `NULL`.

  pre:
  see: `canonical_representation_example` "Canonical Representation Example"

  </details>

  **Implementation in header:** [xxhash.h:3827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3827) · [LMX adapter: hash.lm2:2856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2856)

  Source: [xxhash.h:1035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1035) · [LMX adapter: hash.lm2:2856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2856) · [xxhash.h:1047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1047) · [LMX adapter: hash.lm2:2856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2856)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_xxhash_modern.md#method-capi_bb994af40cae9290).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1047 (xxhash_modern: XXH64_hashFromCanonical)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1047) · [LMX adapter: hash.lm2:2856](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2856)

[All operator groups](../operators.en.md)
